#!/usr/bin/env python3
"""
Convert nand2tetris hardware test scripts (.tst + .cmp) into cocotb test modules.

    python tests/_dev/tst2cocotb.py PROJECTS_DIR -o tests [--no-verify]

For every .tst that targets a chip (`load X.hdl`) or a Hack program on the
Computer (`load X.asm`), one `tests/<project>/test_<name>.py` is emitted, plus a
copy of any referenced .hack/.asm program.  Scripts that need the GUI/keyboard
(`while`, `press`, `select`) or the VM/Jack toolchain are reported as skipped.

Verification (on by default): the script is replayed in pure Python and every
input/`time` column is compared with the matching .cmp column.  This proves the
parser reproduces the original script's semantics; output columns are then
checked at simulation time by cocotb.
"""

from __future__ import annotations

import argparse
import re
import shutil
import sys
from dataclasses import dataclass, field
from pathlib import Path

UNSUPPORTED = {"press", "release", "select", "breakpoint"}


# --------------------------------------------------------------------------- #
# Parsing
# --------------------------------------------------------------------------- #
@dataclass
class Cmd:
    words: list[str]


@dataclass
class Repeat:
    count: int
    body: list = field(default_factory=list)


@dataclass
class While:
    name: str
    op: str          # "<>" or "="
    value: int
    body: list = field(default_factory=list)


def strip_comments(text: str) -> str:
    text = text.replace("\r", "")
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    out = []
    for line in text.split("\n"):
        # keep // inside quoted strings
        in_str, cut = False, None
        for i, ch in enumerate(line):
            if ch == '"':
                in_str = not in_str
            elif not in_str and line.startswith("//", i):
                cut = i
                break
        out.append(line if cut is None else line[:cut])
    return "\n".join(out)


def parse_script(text: str) -> list:
    tokens = re.findall(r'"[^"]*"|\{|\}|[,;]|[^\s,;{}"]+', strip_comments(text))
    root: list = []
    stack = [root]
    words: list[str] = []

    def flush():
        nonlocal words
        if words:
            stack[-1].append(Cmd(words))
            words = []

    for tok in tokens:
        if tok in (",", ";"):
            flush()
        elif tok == "{":
            if len(words) == 2 and words[0] == "repeat":
                node = Repeat(int(words[1]))
            elif len(words) == 4 and words[0] == "while" and words[2] in ("<>", "="):
                node = While(words[1], words[2], parse_value(words[3]))
            else:
                raise ValueError(f"unsupported block: {' '.join(words)} {{")
            words = []
            stack[-1].append(node)
            stack.append(node.body)
        elif tok == "}":
            flush()
            stack.pop()
        else:
            words.append(tok)
    flush()
    if len(stack) != 1:
        raise ValueError("unbalanced braces")
    return root


def parse_value(tok: str) -> int:
    m = re.fullmatch(r"%([BDXbdx])(-?[0-9A-Fa-f]+)", tok)
    if m:
        base = {"B": 2, "D": 10, "X": 16}[m.group(1).upper()]
        return int(m.group(2), base)
    return int(tok)


def parse_cmp(text: str):
    rows = [ln for ln in text.replace("\r", "").split("\n") if ln.strip().startswith("|")]
    cells = [[c.strip() for c in ln.strip().strip("|").split("|")] for ln in rows]
    return cells[0], cells[1:]


# --------------------------------------------------------------------------- #
# Analysis of one test
# --------------------------------------------------------------------------- #
def flatten_commands(nodes):
    for n in nodes:
        if isinstance(n, (Repeat, While)):
            yield from flatten_commands(n.body)
        else:
            yield n


def walk(nodes):
    for n in nodes:
        yield n
        if isinstance(n, (Repeat, While)):
            yield from walk(n.body)


@dataclass
class Spec:
    tst: Path
    name: str
    top: str
    clocked: bool
    columns: list            # [(name, fmt_char)]
    checked: list            # column names compared in simulation
    expected: list           # [dict]
    body: list
    programs: list


def build_spec(tst: Path) -> Spec:
    nodes = parse_script(tst.read_text())
    cmds = list(flatten_commands(nodes))

    top, programs, out_list, cmp_file = None, [], None, None
    for c in cmds:
        w = c.words
        if w[0] in UNSUPPORTED:
            raise ValueError(f"uses unsupported command '{w[0]}' (interactive/GUI)")
        if w[0] == "load":
            if w[1].endswith(".hdl"):
                top = w[1][:-4]
            else:
                programs.append(w[1])
        elif w[0] == "ROM32K" and w[1] == "load":
            programs.append(w[2])
        elif w[0] == "output-list":
            out_list = w[1:]
        elif w[0] == "compare-to":
            cmp_file = w[1]
    if out_list is None or cmp_file is None:
        raise ValueError("missing output-list / compare-to")
    if top is None:
        top = "Computer"

    columns = []
    for spec in out_list:
        m = re.fullmatch(r"(.+?)%([BDXS])\d+\.\d+\.\d+", spec)
        if not m:
            raise ValueError(f"bad output-list entry {spec!r}")
        columns.append((m.group(1), m.group(2)))

    set_targets = {c.words[1] for c in cmds if c.words[0] == "set"}
    # Plain DUT input ports are echoed from the script (verified at generation
    # time); everything else (outputs, probes such as RAM16K[0]) is checked.
    checked = [n for n, f in columns
               if f != "S" and not (n in set_targets and "[" not in n)]

    header, rows = parse_cmp((tst.parent / cmp_file).read_text())
    if len(header) != len(columns):
        raise ValueError(f"{cmp_file}: {len(header)} columns, output-list has {len(columns)}")
    expected = []
    for r in rows:
        d = {}
        for (name, fmt), cell in zip(columns, r):
            if name in checked:
                d[name] = None if set(cell) <= {"*"} else int(cell, {"B": 2, "D": 10, "X": 16}[fmt])
        expected.append(d)

    for prog in programs:
        if not (tst.parent / prog).exists():
            raise ValueError(f"program {prog} not found (it is produced by your own "
                             f"assembler/VM translator, so there is nothing to run yet)")

    clocked = any(c.words[0] in ("tick", "tock", "ticktock") for c in cmds)
    return Spec(tst, tst.stem.replace("-", "_"), top, clocked, columns, checked,
                expected, nodes, programs)


# --------------------------------------------------------------------------- #
# Verification: replay the script, compare input + time columns with .cmp
# --------------------------------------------------------------------------- #
def verify(spec: Spec) -> int:
    header, rows = parse_cmp((spec.tst.parent / next(
        c.words[1] for c in flatten_commands(spec.body) if c.words[0] == "compare-to")).read_text())
    state: dict[str, int] = {}
    st = {"t": 0, "plus": False, "row": 0}
    problems = []

    def check_row():
        row = rows[st["row"]]
        for (name, fmt), cell in zip(spec.columns, row):
            if fmt == "S":
                want = f"{st['t']}{'+' if st['plus'] else ''}"
                if cell != want:
                    problems.append(f"row {st['row']}: time {cell!r} != {want!r}")
            elif name not in spec.checked:
                want = int(cell, {"B": 2, "D": 10, "X": 16}[fmt])
                got = state.get(name, 0)
                # compare modulo 16 bits (negative decimals)
                if (got & 0xFFFF) != (want & 0xFFFF):
                    problems.append(f"row {st['row']}: {name} script={got} cmp={want}")
        st["row"] += 1

    def run(nodes):
        for n in nodes:
            if isinstance(n, While):      # interactive/keyboard wait: no state change
                continue
            if isinstance(n, Repeat):
                body = [c.words[0] for c in n.body if isinstance(c, Cmd)]
                if all(isinstance(c, Cmd) for c in n.body) and set(body) <= {"tick", "tock", "ticktock"} \
                        and body in (["ticktock"], ["tick", "tock"]):
                    st["t"] += n.count
                    st["plus"] = False
                    continue
                for _ in range(n.count):
                    run(n.body)
                continue
            w = n.words
            if w[0] == "set":
                state[w[1]] = parse_value(w[2])
            elif w[0] == "tick":
                st["plus"] = True
            elif w[0] == "tock":
                st["t"] += 1
                st["plus"] = False
            elif w[0] == "ticktock":
                st["t"] += 1
                st["plus"] = False
            elif w[0] == "output":
                if st["row"] >= len(rows):
                    problems.append("more output commands than .cmp rows")
                    st["row"] += 1
                else:
                    check_row()

    run(spec.body)
    if st["row"] != len(rows):
        problems.append(f"script emits {st['row']} rows, .cmp has {len(rows)}")
    if problems:
        raise ValueError("verification failed: " + "; ".join(problems[:5]))
    return len(rows)


# --------------------------------------------------------------------------- #
# Code generation
# --------------------------------------------------------------------------- #
def emit_nodes(nodes, indent: int, out: list[str]):
    pad = "    " * indent
    for n in nodes:
        if isinstance(n, While):
            pyop = "!=" if n.op == "<>" else "=="
            out.append(f'{pad}await t.set("keyboard", {n.value})  # hold the key the script waits for')
            out.append(f'{pad}while await t.read("{n.name}") {pyop} {n.value}:')
            out.append(f"{pad}    await t.guard()")
            emit_nodes(n.body, indent + 1, out)
            continue
        if isinstance(n, Repeat):
            body = [c.words[0] for c in n.body if isinstance(c, Cmd)]
            if all(isinstance(c, Cmd) for c in n.body) and body in (["ticktock"], ["tick", "tock"]):
                out.append(f"{pad}await t.ticktock({n.count})")
                continue
            out.append(f"{pad}for _ in range(t.cap({n.count})):")
            before = len(out)
            emit_nodes(n.body, indent + 1, out)
            if len(out) == before:
                out.append(f"{pad}    pass")
            continue
        w = n.words
        c = w[0]
        if c == "set":
            out.append(f'{pad}await t.set("{w[1]}", {parse_value(w[2])})')
        elif c in ("eval", "tick", "tock", "output"):
            out.append(f"{pad}await t.{c}()")
        elif c == "ticktock":
            out.append(f"{pad}await t.ticktock()")
        elif c == "echo":
            out.append(f"{pad}t.echo({w[1]})")
        elif c == "load" and not w[1].endswith(".hdl"):
            out.append(f'{pad}await t.load_rom("{w[1]}")')
        elif c == "ROM32K":
            out.append(f'{pad}await t.load_rom("{w[2]}")')
        elif c in ("load", "output-file", "compare-to", "output-list", "clear-echo"):
            pass
        else:
            raise ValueError(f"unsupported command: {' '.join(w)}")


def render(spec: Spec, rel_src: str) -> str:
    lines = [
        f'"""cocotb test for `{spec.top}`, generated from {rel_src} by tests/_dev/tst2cocotb.py."""',
        "",
        "from pathlib import Path",
        "",
        "import cocotb",
        "from run_tests import Bench",
        "",
        f'TOP = "{spec.top}"',
        f"CLOCKED = {spec.clocked}",
        "",
        "COLUMNS = [",
    ]
    lines += [f'    ("{n}", "{f}"),' for n, f in spec.columns]
    lines += ["]", f"CHECKED = {spec.checked!r}", "", "EXPECTED = ["]
    lines += [f"    {row!r}," for row in spec.expected]
    lines += [
        "]",
        "",
        "",
        "@cocotb.test()",
        f"async def test_{spec.name}(dut):",
        "    t = Bench(dut, COLUMNS, CHECKED, EXPECTED, clocked=CLOCKED,",
        "              program_dir=Path(__file__).parent)",
        "    await t.start()",
    ]
    if any(isinstance(n, While) for n in walk(spec.body)):
        lines.append('    await t.set("keyboard", 0)  # no key held until the script asks for one')
    emit_nodes(spec.body, 1, lines)
    lines += ["    await t.finish()", ""]
    return "\n".join(lines)


# --------------------------------------------------------------------------- #
def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    ap.add_argument("projects", type=Path, help="path to the `projects` folder")
    ap.add_argument("-o", "--out", type=Path, default=Path("tests"))
    ap.add_argument("--no-verify", action="store_true")
    args = ap.parse_args()

    done, skipped = [], []
    for tst in sorted(args.projects.rglob("*.tst")):
        if tst.stem.endswith("VME"):          # VM-emulator scripts, not hardware
            continue
        rel = tst.relative_to(args.projects)
        try:
            text = tst.read_text()
            if re.search(r"^\s*load\s+\S+\.vm\b|^\s*load\s*,?\s*$", strip_comments(text), re.M) \
                    or "vm" in {c.words[0] for c in flatten_commands(parse_script(text))
                                if isinstance(c, Cmd)}:
                raise ValueError("VM-translator test (not hardware)")
            spec = build_spec(tst)
            rows = 0 if args.no_verify else verify(spec)
            dest = args.out / rel.parts[0] / ("" if len(rel.parts) < 3 else rel.parts[1])
            dest.mkdir(parents=True, exist_ok=True)
            (dest / f"test_{spec.name}.py").write_text(render(spec, rel.as_posix()))
            for prog in spec.programs:
                src = tst.parent / prog
                if src.exists():
                    shutil.copy(src, dest / prog)
            done.append((rel.as_posix(), rows))
        except Exception as e:  # noqa: BLE001
            skipped.append((rel.as_posix(), str(e)))

    print(f"converted {len(done)} test(s):")
    for r, n in done:
        print(f"  ok   {r}" + (f"  ({n} rows verified)" if n else ""))
    if skipped:
        print(f"skipped {len(skipped)}:")
        for r, why in skipped:
            print(f"  skip {r}: {why}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
