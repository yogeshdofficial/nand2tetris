#!/usr/bin/env python3
"""n2t - nand2tetris test runner for SystemVerilog + cocotb (single file; tests live in tests/).

    python run_tests.py                 run everything it finds
    python run_tests.py and not alu     only these chips (names ignore case, _ and _n2t)
    python run_tests.py p1 | -w | -f    project 1 | watch for saves | re-run failures
    python run_tests.py --new Mux       create mux.sv with the right ports
    python run_tests.py --list | --doctor | --init | --help

This file has four parts: (1) the testbench runtime the tests import (`Bench`), (2) golden models
for projects 1-3, (3) a Verilog scanner for auto-discovery, (4) the runner / CLI.
Pins are matched to your ports by name (case/underscore-insensitive, aliases, then position); modules
by name ignoring `_n2t`; only the files a module needs are compiled. Statuses: PASS FAIL BUILD-FAIL
PIN-ERROR TIMEOUT, WIP (empty module or `// n2t: wip`), TODO (no module yet)."""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import difflib
import itertools
import hashlib
import json
import threading
import os
import random
import re
import shutil
import signal
import subprocess
import sys
import time
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable

try:                                    # the runner itself works (and explains) without cocotb
    import cocotb
    from cocotb.triggers import Timer
except ImportError:                     # pragma: no cover
    cocotb = Timer = None

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))


# ============================================================================
# 1. Testbench runtime (runs inside the simulator; tests do `from run_tests import Bench`)
# ============================================================================

CLOCK_PORT = "clk"
SETTLE_NS = 1

# run_tests.py injects these (discovered from your RTL + n2t.toml):
#   N2T_PIN_MAP  {"out": "y", ...}       Hack pin name  -> your port name
#   N2T_PROBES   {"ARegister": "..."}    internal probe path overrides
#   N2T_RAM_MAP  [[0, 16384, "..."]...]  Hack memory map override
def _env_json(name, default):
    raw = os.environ.get(name)
    if not raw:
        return default
    try:
        return json.loads(raw)
    except ValueError as e:                      # pragma: no cover
        raise RuntimeError(f"{name} is not valid JSON: {e}") from None


PIN_MAP: dict[str, str] = _env_json("N2T_PIN_MAP", {})
ASM_MAP: dict[str, str] = _env_json("N2T_ASM", {})      # program name -> your file
MAX_SHOWN = int(os.environ.get("N2T_MAX_SHOWN", "5"))

# name -> hierarchical path under the DUT.  ADJUST FOR YOUR DESIGN.
PROBES: dict[str, str] = {
    "ARegister": "cpu.a_reg",
    "DRegister": "cpu.d_reg",
    "PC": "cpu.pc_reg",
    "RAM16K": "memory.ram16k.mem[{i}]",
    "ROM32K": "rom.mem[{i}]",
}

# Full Hack memory map used by `RAM[n]` (Mult/Fill tests running on Computer):
# (first address, one-past-last address, path with {i} = offset into segment).
RAM_MAP: list[tuple[int, int, str]] = [
    (0, 16384, "memory.ram16k.mem[{i}]"),
    (16384, 24576, "memory.screen.mem[{i}]"),
    (24576, 24577, os.environ.get("HACK_RAM_KBD", "memory.keyboard")),
]
PROBES.update(_env_json("N2T_PROBES", {}))
RAM_MAP[:] = [tuple(r) for r in _env_json("N2T_RAM_MAP", RAM_MAP)]

# Memory.tst simulates the keyboard by holding a key; the Memory module must
# therefore expose a `keyboard` input port (16-bit key code).
KEYBOARD_PORT = "keyboard"

# Optional cap on huge `repeat` blocks (e.g. repeat 1000000 in Rect tests).
MAX_REPEAT = int(os.environ["HACK_MAX_REPEAT"]) if "HACK_MAX_REPEAT" in os.environ else None


# --------------------------------------------------------------------------- #
# Pin lookup with friendly errors (shared by Bench and the model tests)
# --------------------------------------------------------------------------- #
def _norm(n: str) -> str:
    return re.sub(r"[^a-z0-9]", "", n.lower())


def dut_pins(dut) -> list[str]:
    """Names of the DUT's top-level signals (best effort)."""
    try:
        return sorted({h._name for h in dut})
    except Exception:                               # noqa: BLE001
        return []


def pin(dut, name: str):
    """Handle for Hack pin `name`: explicit map -> exact -> case/underscore-insensitive."""
    want = PIN_MAP.get(name, name)
    h = getattr(dut, want, None)
    if h is not None:
        return h
    pins = dut_pins(dut)
    hits = [p for p in pins if _norm(p) == _norm(want)]
    if len(hits) == 1:
        return getattr(dut, hits[0])
    import difflib
    near = difflib.get_close_matches(want, pins, n=3, cutoff=0.4)
    raise AttributeError(
        f"pin '{name}' not found on module '{getattr(dut, '_name', '?')}'. "
        f"Ports it has: {', '.join(pins) or '(unknown)'}."
        + (f" Closest: {', '.join(near)}." if near else "")
        + f" Fix: rename the port, or add  [pins]  {name} = \"<your port>\"  to n2t.toml")


def tie_off_extras(dut) -> None:
    """Drive input ports the Hack chip doesn't have (e.g. an extra `rst`) to 0."""
    for name in _env_json("N2T_TIE0", []):
        h = getattr(dut, name, None)
        if h is not None:
            h.value = 0


def fmt_val(v: int, fmt: str, width: int) -> str:
    """Render a value the way the .tst column would (B/X/D)."""
    m = (1 << width) - 1
    u = v & m
    if fmt == "B":
        return format(u, f"0{width}b")
    if fmt == "X":
        return "0x" + format(u, f"0{(width + 3) // 4}x")
    return str(u - (1 << width) if width == 16 and u >> 15 else u)   # Hack: only 16-bit is signed


# --------------------------------------------------------------------------- #
# Hack assembler (for tests that `load X.asm`)
# --------------------------------------------------------------------------- #
_COMP = {
    "0": "0101010", "1": "0111111", "-1": "0111010", "D": "0001100",
    "A": "0110000", "!D": "0001101", "!A": "0110001", "-D": "0001111",
    "-A": "0110011", "D+1": "0011111", "A+1": "0110111", "D-1": "0001110",
    "A-1": "0110010", "D+A": "0000010", "D-A": "0010011", "A-D": "0000111",
    "D&A": "0000000", "D|A": "0010101",
    "M": "1110000", "!M": "1110001", "-M": "1110011", "M+1": "1110111",
    "M-1": "1110010", "D+M": "1000010", "D-M": "1010011", "M-D": "1000111",
    "D&M": "1000000", "D|M": "1010101",
}
_COMP.update({"A+D": _COMP["D+A"], "M+D": _COMP["D+M"], "A&D": _COMP["D&A"],
              "M&D": _COMP["D&M"], "A|D": _COMP["D|A"], "M|D": _COMP["D|M"],
              "1+D": _COMP["D+1"], "1+A": _COMP["A+1"], "1+M": _COMP["M+1"]})
_DEST = {"": "000", "M": "001", "D": "010", "MD": "011", "DM": "011", "A": "100",
         "AM": "101", "MA": "101", "AD": "110", "DA": "110", "AMD": "111"}
_JUMP = {"": "000", "JGT": "001", "JEQ": "010", "JGE": "011",
         "JLT": "100", "JNE": "101", "JLE": "110", "JMP": "111"}


def assemble(text: str) -> list[int]:
    """Assemble Hack assembly into a list of 16-bit instruction words."""
    symbols = {"SP": 0, "LCL": 1, "ARG": 2, "THIS": 3, "THAT": 4,
               "SCREEN": 16384, "KBD": 24576}
    symbols.update({f"R{i}": i for i in range(16)})
    lines = []
    for raw in text.splitlines():
        line = re.sub(r"//.*", "", raw).replace(" ", "").replace("\t", "").strip()
        if line:
            lines.append(line)
    pc, body = 0, []
    for line in lines:
        m = re.fullmatch(r"\((.+)\)", line)
        if m:
            symbols[m.group(1)] = pc
        else:
            body.append(line)
            pc += 1
    nxt, words = 16, []
    for line in body:
        if line.startswith("@"):
            sym = line[1:]
            if sym.isdigit():
                val = int(sym)
            else:
                if sym not in symbols:
                    symbols[sym] = nxt
                    nxt += 1
                val = symbols[sym]
            words.append(val & 0x7FFF)
        else:
            dest, rest = line.split("=", 1) if "=" in line else ("", line)
            comp, jump = rest.split(";", 1) if ";" in rest else (rest, "")
            words.append(int("111" + _COMP[comp] + _DEST[dest] + _JUMP[jump], 2))
    return words


def read_program(path: Path) -> list[int]:
    if path.suffix == ".asm":
        return assemble(path.read_text())
    return [int(l.strip(), 2) for l in path.read_text().splitlines() if l.strip()]


# --------------------------------------------------------------------------- #
# Test bench
# --------------------------------------------------------------------------- #
def _resolve(root, path: str, i: int | None):
    # When the DUT *is* the sub-block (e.g. top = CPU), drop the leading
    # "cpu." / "memory." / "rom." hop of the default probe pat
    orig = path
    first = path.split(".")[0].split("[")[0]
    own = str(getattr(root, "_name", "")).lower()
    if "." in path and (first.lower() == own or not hasattr(root, first)):
        path = path.split(".", 1)[1]
    obj = root
    for seg in path.split("."):
        m = re.fullmatch(r"(\w+)(?:\[(\{i\}|\d+)\])?", seg)
        if not m:
            raise ValueError(f"bad probe segment {seg!r} in {path!r}")
        try:
            obj = getattr(obj, m.group(1))
            if m.group(2) is not None:
                idx = i if m.group(2) == "{i}" else int(m.group(2))
                obj = obj[idx]
        except (AttributeError, IndexError, KeyError) as e:
            have = ", ".join(dut_pins(obj)[:12]) or "?"
            raise AttributeError(
                f"internal probe '{orig}' failed at '{seg}' ({e}). This test peeks at internal "
                f"state; point it at your hierarchy with [probes] in n2t.toml "
                f"(e.g. ARegister = \"cpu.a_reg\"). Signals visible there: {have}") from None
    return obj


class Bench:
    """Replays a .tst script against a DUT and checks ``output`` rows."""

    def __init__(self, dut, columns, checked, expected, *, clocked, program_dir=None,
                 probes=None):
        self.dut = dut
        self.columns = columns          # [(name, fmt)]
        self.checked = set(checked)     # column names compared against .cmp
        self.expected = expected        # list[dict name->value]
        self.clocked = clocked
        self.row = 0
        self.program_dir = Path(program_dir) if program_dir else Path(".")
        self.probes = dict(PROBES, **(probes or {}))
        self.core = getattr(dut, "n2t_dut", dut)       # the real chip (inside the wrapper, if any)
        self.errors: list[str] = []
        self.cur: dict[str, int] = {}       # last value written to each input pin
        self.phase = "tock"
        self._snap: dict = {}
        self._pins = [n for n in self.checked if "[" not in n]

    # -- lifecycle -------------------------------------------------------- #
    async def start(self):
        tie_off_extras(self.dut)
        if self.clocked:
            pin(self.dut, CLOCK_PORT).value = 0
        await Timer(SETTLE_NS, unit="ns")

    async def finish(self):
        if self.errors:
            shown = self.errors[:MAX_SHOWN]
            more = len(self.errors) - len(shown)
            tail = f"\n... and {more} more mismatching cell(s)" if more > 0 else ""
            raise AssertionError(
                f"{len(self.errors)} mismatch(es) in {self.row} row(s):\n"
                + "\n".join(shown) + tail)
        assert self.row == len(self.expected), (
            f"script produced {self.row} output rows, .cmp has {len(self.expected)}")

    # -- name resolution -------------------------------------------------- #
    @staticmethod
    def _split(name: str):
        m = re.fullmatch(r"(\w+)\[(\d*)\]", name)
        if m:
            return m.group(1), (int(m.group(2)) if m.group(2) else None), True
        return name, None, False

    def _handle(self, name: str):
        base, idx, is_probe = self._split(name)
        if base == "RAM" and is_probe and idx is not None:
            for lo, hi, path in RAM_MAP:
                if lo <= idx < hi:
                    return _resolve(self.core, path, idx - lo)
            raise IndexError(f"RAM[{idx}] outside the Hack memory map")
        if base in self.probes and (is_probe or not hasattr(self.dut, base)):
            return _resolve(self.core, self.probes[base], idx)
        return pin(self.dut, base)

    @staticmethod
    def _width(h, default=16):
        try:
            return len(h)
        except Exception:
            return default

    # -- script commands -------------------------------------------------- #
    async def set(self, name: str, value: int):
        h = self._handle(name)
        w = self._width(h)
        h.value = value & ((1 << w) - 1)
        self.cur[name] = value & ((1 << w) - 1)
        self._snap = {}                 # inputs changed: pre-edge snapshot is stale

    async def eval(self):
        await Timer(SETTLE_NS, unit="ns")

    async def read(self, name: str) -> int:
        await Timer(SETTLE_NS, unit="ns")
        return int(self._handle(name).value)

    async def guard(self, limit: int = 100_000):
        """Hang protection for `while` loops translated from .tst scripts."""
        self._loops = getattr(self, "_loops", 0) + 1
        assert self._loops <= limit, "while-loop from .tst did not terminate"

    async def tick(self, snapshot: bool = True):
        clk = pin(self.dut, CLOCK_PORT)
        clk.value = 0
        await Timer(SETTLE_NS, unit="ns")
        self._snap = ({n: self._handle(n).value for n in self._pins}
                      if snapshot else {})
        clk.value = 1                   # rising edge
        await Timer(SETTLE_NS, unit="ns")
        self.phase = "tick"

    async def tock(self):
        await Timer(SETTLE_NS, unit="ns")
        self.phase = "tock"
        self._snap = {}

    async def ticktock(self, n: int = 1):
        n = self.cap(n)
        if n >= 64 and hasattr(self.dut, "n2t_go"):
            # run_tests.py wrapped the chip in a tiny Verilog top that can generate `n` clock cycles
            # by itself: one cocotb wake-up instead of ~3 per cycle (the dominant cost in cocotb).
            clk = pin(self.dut, CLOCK_PORT)
            clk.value = 0
            self.dut.n2t_n.value = n
            await Timer(SETTLE_NS, unit="ns")
            self.dut.n2t_go.value = 1
            await Timer(2 * n * SETTLE_NS + SETTLE_NS, unit="ns")
            self.dut.n2t_go.value = 0
            await Timer(SETTLE_NS, unit="ns")
            self.phase, self._snap = "tock", {}
            return
        for _ in range(n):
            await self.tick(snapshot=False)
            await self.tock()

    def cap(self, n: int) -> int:
        return min(n, MAX_REPEAT) if MAX_REPEAT is not None else n

    def echo(self, msg: str):
        self.dut._log.info(msg)

    async def load_rom(self, filename: str):
        path = Path(ASM_MAP.get(filename) or self.program_dir / filename)
        self.dut._log.info(f"loading program {path}")
        words = read_program(path)
        rom = self.probes["ROM32K"]
        for i, w in enumerate(words):
            _resolve(self.core, rom, i).value = w

    def _ctx(self) -> str:
        """Inputs at the time of the failing row, formatted like the .tst columns."""
        fmts = dict(self.columns)
        parts = []
        for n, v in self.cur.items():
            if "[" in n:
                continue
            w = self._width(self._handle(n))
            parts.append(f"{n}={fmt_val(v, fmts.get(n, 'D'), w)}")
        return " ".join(parts)

    async def output(self):
        await Timer(SETTLE_NS, unit="ns")
        if self.row >= len(self.expected):
            self.errors.append(f"row {self.row}: more output commands than .cmp rows")
            self.row += 1
            return
        exp = self.expected[self.row]
        fmts = dict(self.columns)
        bad = []
        for name, _fmt in self.columns:
            if name not in self.checked:
                continue
            if exp.get(name) is None:      # '*' don't-care cell in .cmp
                continue
            h = self._handle(name)
            w = self._width(h)
            val = self._snap[name] if (self.phase == "tick" and name in self._snap) else h.value
            if not val.is_resolvable:
                hint = (" (state never initialised? give flip-flops `initial q = 0;`)"
                        if self.clocked else " (undriven / unconnected output?)")
                bad.append(f"{name} = {val}{hint}")
                continue
            mask = (1 << w) - 1
            got, want = int(val) & mask, exp[name] & mask
            if got != want:
                f = fmts.get(name, "D")
                bad.append(f"{name}: got {fmt_val(got, f, w)}, want {fmt_val(want, f, w)}")
        if bad:
            when = f" [after {self.phase}]" if self.clocked else ""
            self.errors.append(f"row {self.row}{when}: inputs: {self._ctx() or '-'}  ->  "
                               + "; ".join(bad))
        self.row += 1


# ============================================================================
# 2. Golden models (projects 1-3) - extra checking beyond the official .tst/.cmp
# ============================================================================
M16 = 0xFFFF
SEED = int(os.environ.get("N2T_SEED", "20240607"))
RANDOM_BUDGET = int(os.environ.get("N2T_RANDOM", "3000"))
STEPS = int(os.environ.get("N2T_STEPS", "4000"))
FULL = os.environ.get("N2T_FULL", "") not in ("", "0")


# --------------------------------------------------------------------------- #
# Specs:  chip -> (inputs, outputs, model)      pins are (name, width)
# --------------------------------------------------------------------------- #
def _b(x):                     # python bool -> 0/1
    return 1 if x else 0


def _alu(d):
    x, y = d["x"], d["y"]
    if d["zx"]: x = 0
    if d["nx"]: x = ~x & M16
    if d["zy"]: y = 0
    if d["ny"]: y = ~y & M16
    r = (x + y) & M16 if d["f"] else (x & y)
    if d["no"]: r = ~r & M16
    return {"out": r, "zr": _b(r == 0), "ng": r >> 15}


def _mux_n(names):
    return lambda d: {"out": d[names[d["sel"]]]}


def _dmux_n(outs):
    return lambda d: {o: (d["in"] if d["sel"] == i else 0) for i, o in enumerate(outs)}


SPECS: dict[str, tuple[list, list, Callable]] = {
    "Not":   ([("in", 1)], [("out", 1)], lambda d: {"out": d["in"] ^ 1}),
    "And":   ([("a", 1), ("b", 1)], [("out", 1)], lambda d: {"out": d["a"] & d["b"]}),
    "Or":    ([("a", 1), ("b", 1)], [("out", 1)], lambda d: {"out": d["a"] | d["b"]}),
    "Xor":   ([("a", 1), ("b", 1)], [("out", 1)], lambda d: {"out": d["a"] ^ d["b"]}),
    "Mux":   ([("a", 1), ("b", 1), ("sel", 1)], [("out", 1)], _mux_n(["a", "b"])),
    "DMux":  ([("in", 1), ("sel", 1)], [("a", 1), ("b", 1)], _dmux_n(["a", "b"])),
    "Not16": ([("in", 16)], [("out", 16)], lambda d: {"out": ~d["in"] & M16}),
    "And16": ([("a", 16), ("b", 16)], [("out", 16)], lambda d: {"out": d["a"] & d["b"]}),
    "Or16":  ([("a", 16), ("b", 16)], [("out", 16)], lambda d: {"out": d["a"] | d["b"]}),
    "Mux16": ([("a", 16), ("b", 16), ("sel", 1)], [("out", 16)], _mux_n(["a", "b"])),
    "Or8Way": ([("in", 8)], [("out", 1)], lambda d: {"out": _b(d["in"])}),
    "Mux4Way16": ([(n, 16) for n in "abcd"] + [("sel", 2)], [("out", 16)], _mux_n(list("abcd"))),
    "Mux8Way16": ([(n, 16) for n in "abcdefgh"] + [("sel", 3)], [("out", 16)],
                  _mux_n(list("abcdefgh"))),
    "DMux4Way": ([("in", 1), ("sel", 2)], [(n, 1) for n in "abcd"], _dmux_n(list("abcd"))),
    "DMux8Way": ([("in", 1), ("sel", 3)], [(n, 1) for n in "abcdefgh"],
                 _dmux_n(list("abcdefgh"))),
    "HalfAdder": ([("a", 1), ("b", 1)], [("sum", 1), ("carry", 1)],
                  lambda d: {"sum": (d["a"] + d["b"]) & 1, "carry": (d["a"] + d["b"]) >> 1}),
    "FullAdder": ([("a", 1), ("b", 1), ("c", 1)], [("sum", 1), ("carry", 1)],
                  lambda d: {"sum": (d["a"] + d["b"] + d["c"]) & 1,
                             "carry": (d["a"] + d["b"] + d["c"]) >> 1}),
    "Add16": ([("a", 16), ("b", 16)], [("out", 16)], lambda d: {"out": (d["a"] + d["b"]) & M16}),
    "Inc16": ([("in", 16)], [("out", 16)], lambda d: {"out": (d["in"] + 1) & M16}),
    "ALU": ([("x", 16), ("y", 16)] + [(n, 1) for n in ("zx", "nx", "zy", "ny", "f", "no")],
            [("out", 16), ("zr", 1), ("ng", 1)], _alu),
}

# sequential chips: (extra pins besides clk, kind, size)
SEQ_SPECS: dict[str, dict] = {
    "Bit":      dict(inputs=[("in", 1), ("load", 1)], outputs=[("out", 1)], kind="reg", width=1),
    "Register": dict(inputs=[("in", 16), ("load", 1)], outputs=[("out", 16)], kind="reg", width=16),
    "PC":       dict(inputs=[("in", 16), ("reset", 1), ("load", 1), ("inc", 1)],
                     outputs=[("out", 16)], kind="pc", width=16),
    "RAM8":     dict(inputs=[("in", 16), ("load", 1), ("address", 3)], outputs=[("out", 16)],
                     kind="ram", width=16, size=8),
    "RAM64":    dict(inputs=[("in", 16), ("load", 1), ("address", 6)], outputs=[("out", 16)],
                     kind="ram", width=16, size=64),
    "RAM512":   dict(inputs=[("in", 16), ("load", 1), ("address", 9)], outputs=[("out", 16)],
                     kind="ram", width=16, size=512),
    "RAM4K":    dict(inputs=[("in", 16), ("load", 1), ("address", 12)], outputs=[("out", 16)],
                     kind="ram", width=16, size=4096),
    "RAM16K":   dict(inputs=[("in", 16), ("load", 1), ("address", 14)], outputs=[("out", 16)],
                     kind="ram", width=16, size=16384),
}


def pins_of(chip: str):
    """(inputs, outputs, clocked) for any chip with a golden model, else None."""
    if chip in SPECS:
        i, o, _ = SPECS[chip]
        return list(i), list(o), False
    if chip in SEQ_SPECS:
        s = SEQ_SPECS[chip]
        return list(s["inputs"]), list(s["outputs"]), True
    return None


# --------------------------------------------------------------------------- #
# Vector generation
# --------------------------------------------------------------------------- #
def corners(w: int) -> list[int]:
    m = (1 << w) - 1
    c = {0, 1, 2, m, m - 1, 1 << (w - 1), (1 << (w - 1)) - 1, (1 << (w - 1)) + 1,
         0x5555555555555555 & m, 0xAAAAAAAAAAAAAAAA & m, 0x00FF00FF00FF00FF & m,
         0xFF00FF00FF00FF00 & m, 0x0F0F0F0F0F0F0F0F & m, 0xF0F0F0F0F0F0F0F0 & m}
    return sorted(v & m for v in c)


def walking(w: int) -> list[int]:
    m = (1 << w) - 1
    return sorted({1 << i for i in range(w)} | {m ^ (1 << i) for i in range(w)})


def gen_vectors(inputs, rng: random.Random):
    """All input assignments to try (list of dicts), shuffled deterministically."""
    total = sum(w for _, w in inputs)
    if total <= 16:                                   # exhaustive
        vecs = []
        for v in range(1 << total):
            d, shift = {}, 0
            for n, w in inputs:
                d[n] = (v >> shift) & ((1 << w) - 1)
                shift += w
            vecs.append(d)
        rng.shuffle(vecs)
        return vecs, "exhaustive"

    narrow = [(n, w) for n, w in inputs if w <= 3]
    wide = [(n, w) for n, w in inputs if w > 3]
    combos = [dict(zip((n for n, _ in narrow), vals))
              for vals in itertools.product(*[range(1 << w) for _, w in narrow])] or [{}]
    rnd = max(40, RANDOM_BUDGET // len(combos))
    ww = wide[0][1]
    rm = (1 << ww) - 1
    samples: list[dict] = []
    if len(wide) == 1:
        n = wide[0][0]
        samples += [{n: v} for v in sorted(set(corners(ww)) | set(walking(ww)))]
    elif len(wide) == 2:
        (n1, _), (n2, _) = wide
        cs = corners(ww)
        samples += [{n1: a, n2: b} for a in cs for b in cs]
        samples += [{n1: a, n2: b} for a in walking(ww)[:8] for b in (1, rm)]
    else:
        for hi in (0, rm):
            samples.append({n: hi for n, _ in wide})
        for n, _ in wide:
            samples.append({m: (rm if m == n else 0) for m, _ in wide})
            samples.append({m: (0 if m == n else rm) for m, _ in wide})
    for _ in range(rnd):
        samples.append({n: rng.getrandbits(w) for n, w in wide})
    if len(wide) >= 3:                                # distinct values on every data input
        for _ in range(rnd):
            vals = rng.sample(range(1 << ww), len(wide))
            samples.append({n: v for (n, _), v in zip(wide, vals)})
    vecs = [{**c, **s} for c in combos for s in samples]
    rng.shuffle(vecs)
    return vecs, f"{len(vecs)} vectors (corner+random, seed {SEED})"


# --------------------------------------------------------------------------- #
# Runners (cocotb imported lazily)
# --------------------------------------------------------------------------- #
def _fmt(v, w):
    return str(v) if w == 1 else (f"0x{v:0{(w + 3) // 4}x}" if w > 4 else format(v, f"0{w}b"))


class _Report:
    def __init__(self, chip):
        self.chip, self.errors, self.checks = chip, [], 0

    def add(self, msg):
        self.errors.append(msg)

    def done(self, what):
        if self.errors:
            shown = self.errors[:MAX_SHOWN]
            more = len(self.errors) - len(shown)
            raise AssertionError(
                f"{self.chip}: {len(self.errors)} mismatch(es) in {self.checks} checks ({what}):\n"
                + "\n".join(shown) + (f"\n... and {more} more" if more > 0 else ""))


def _read(h, name, w, report, ctx):
    v = h.value
    if not v.is_resolvable:
        report.add(f"{ctx}: {name} = {v} (undriven/uninitialised)")
        return None
    return int(v) & ((1 << w) - 1)


async def run_comb(dut, chip: str):
    from cocotb.triggers import Timer

    inputs, outputs, model = SPECS[chip]
    tie_off_extras(dut)
    hin = {n: pin(dut, n) for n, _ in inputs}
    hout = {n: pin(dut, n) for n, _ in outputs}
    rng = random.Random(SEED)
    vecs, what = gen_vectors(inputs, rng)
    dut._log.info(f"{chip}: {what}")
    rep = _Report(chip)
    widths = dict(inputs) | dict(outputs)
    for v in vecs:
        for n, x in v.items():
            hin[n].value = x
        await Timer(1, unit="ns")
        want = model(v)
        rep.checks += 1
        ctx = "inputs: " + " ".join(f"{n}={_fmt(v[n], widths[n])}" for n, _ in inputs)
        for n, _ in outputs:
            got = _read(hout[n], n, widths[n], rep, ctx)
            if got is not None and got != want[n]:
                rep.add(f"{ctx}  ->  {n}: got {_fmt(got, widths[n])}, "
                        f"want {_fmt(want[n], widths[n])}")
    rep.done(what)


class _Seq:
    """Clocked harness: one `step` = set inputs, pre-edge check, rise, check, fall, check."""

    def __init__(self, dut, chip, spec):
        tie_off_extras(dut)
        self.dut, self.chip, self.spec = dut, chip, spec
        self.clk = pin(dut, "clk")
        self.hin = {n: pin(dut, n) for n, _ in spec["inputs"]}
        self.hout = {n: pin(dut, n) for n, _ in spec["outputs"]}
        self.widths = dict(spec["inputs"]) | dict(spec["outputs"])
        self.rep = _Report(chip)
        self.last: dict[str, int] = {}

    def check(self, want, when, ctx):
        """want: dict out->value or None (unknown, skip)."""
        self.rep.checks += 1
        if want is None:
            return
        for n, w in want.items():
            got = _read(self.hout[n], n, self.widths[n], self.rep, f"{when}: {ctx}")
            if got is not None and got != w:
                self.rep.add(f"{when}: {ctx}  ->  {n}: got {_fmt(got, self.widths[n])}, "
                             f"want {_fmt(w, self.widths[n])}")

    async def drive(self, ins):
        from cocotb.triggers import Timer
        self.last = dict(ins)
        for n, v in ins.items():
            self.hin[n].value = v
        await Timer(1, unit="ns")

    def ctx(self):
        return "inputs: " + " ".join(f"{n}={_fmt(v, self.widths[n])}" for n, v in self.last.items())

    async def step(self, ins, pre, post):
        """pre/post: expected outputs before / after the rising edge (dict or None)."""
        from cocotb.triggers import Timer
        await self.drive(ins)
        self.check(pre, "before edge", self.ctx())
        self.clk.value = 1
        await Timer(1, unit="ns")
        self.check(post, "after rising edge", self.ctx())
        self.clk.value = 0
        await Timer(1, unit="ns")
        self.check(post, "after falling edge", self.ctx())


async def run_seq(dut, chip: str):
    from cocotb.triggers import Timer
    spec = SEQ_SPECS[chip]
    h = _Seq(dut, chip, spec)
    h.clk.value = 0
    await Timer(1, unit="ns")
    rng = random.Random(SEED)
    kind, w = spec["kind"], spec["width"]
    mask = (1 << w) - 1
    pick = lambda: rng.choice([0, mask, 1, mask - 1, rng.getrandbits(w), rng.getrandbits(w)]) & mask

    if kind == "reg":
        state = None                                  # unknown until first load
        await h.step({"in": pick(), "load": 0}, None, None)          # must not X-propagate anything
        for i in range(STEPS):
            ld = rng.getrandbits(1) if i else 1
            d = pick()
            new = d if ld else state
            await h.step({"in": d, "load": ld}, {"out": state} if state is not None else None,
                         {"out": new} if new is not None else None)
            state = new

    elif kind == "pc":
        state = None
        for i in range(STEPS):
            r = rng.random()
            reset = 1 if (i == 0 or r < 0.05) else 0
            load = rng.getrandbits(1) if rng.random() < 0.4 else 0
            inc = 1 if rng.random() < 0.7 else 0
            d = rng.choice([0, mask, mask - 1, rng.getrandbits(16), rng.getrandbits(16)])
            if reset: new = 0
            elif load: new = d
            elif inc: new = None if state is None else (state + 1) & mask
            else: new = state
            await h.step({"in": d, "reset": reset, "load": load, "inc": inc},
                         {"out": state} if state is not None else None,
                         {"out": new} if new is not None else None)
            state = new

    elif kind == "ram":
        size = spec["size"]
        mem: list[int | None] = [None] * size
        pat = lambda a, inv=0: ((a * 40503 + 0x1234) ^ (0xFFFF if inv else 0)) & mask
        sweeps = [0, 1] if (size <= 4096 or FULL) else [0]
        order = lambda inv: range(size) if not inv else range(size - 1, -1, -1)

        async def write(a, d):
            old = mem[a]
            mem[a] = d
            await h.step({"in": d, "load": 1, "address": a},
                         {"out": old} if old is not None else None, {"out": d})

        async def read_all(tag):
            for a in range(size):
                await h.drive({"in": pat(a, 0), "load": 0, "address": a})
                if mem[a] is not None:
                    h.check({"out": mem[a]}, f"{tag} read", h.ctx())

        h.clk.value = 0
        for inv in sweeps:
            for a in order(inv):
                await write(a, pat(a, inv))
            await read_all(f"sweep{inv}")
        for i in range(STEPS):                        # random mixed ops, boundary-heavy
            a = rng.choice([0, size - 1, rng.randrange(size), rng.randrange(size),
                            rng.randrange(size)])
            ld = rng.getrandbits(1)
            d = pick()
            ins = {"in": d, "load": ld, "address": a}
            pre = {"out": mem[a]} if mem[a] is not None else None
            if ld:
                mem[a] = d
            post = {"out": mem[a]} if mem[a] is not None else None
            await h.step(ins, pre, post)
        await read_all("final")                       # nothing got corrupted by aliasing
    else:                                             # pragma: no cover
        raise ValueError(kind)
    h.rep.done(f"{h.rep.checks} checks, seed {SEED}")


async def run(dut, chip: str):
    if chip in SPECS:
        await run_comb(dut, chip)
    elif chip in SEQ_SPECS:
        await run_seq(dut, chip)
    else:                                             # pragma: no cover
        raise KeyError(f"no model for {chip}")


# ============================================================================
# 3. HDL scanning (no simulator needed)
# ============================================================================

SKIP_DIRS = {".git", ".venv", "venv", "env", "node_modules", "sim_build", "__pycache__",
             "tests", "test", "tb", "testbench", "testbenches", "build", "obj_dir", "out",
             "selfcheck", "tools", ".vscode", ".idea", "work", "docs", "waves"}
RTL_EXT = {".sv", ".v"}
TB_FILE = re.compile(r"(^(test|tb)[_\-]|[_\-](tb|test|testbench)$)", re.I)

# Verilog/SV reserved words that students tend to hit when naming gates.
RESERVED = {
    "and", "or", "not", "nand", "nor", "xor", "xnor", "buf", "bufif0", "bufif1", "notif0",
    "notif1", "pullup", "pulldown", "nmos", "pmos", "cmos", "tran", "input", "output", "inout",
    "wire", "reg", "logic", "bit", "byte", "int", "if", "else", "case", "for", "while", "do",
    "begin", "end", "module", "function", "task", "assign", "always", "initial", "edge", "force",
    "release", "time", "real", "event", "table", "primitive", "default", "disable", "wait",
    "fork", "join", "forever", "repeat", "parameter", "localparam", "integer", "signed",
    "unsigned", "string", "var", "type", "enum", "struct", "union", "class", "package",
    "interface", "program", "final", "return", "break", "continue", "unique", "priority",
}
NOISE_TOKENS = {"n2t", "gate", "chip", "hack", "module", "mod", "top", "impl", "my", "sv"}


def norm(name: str) -> str:
    """Case/underscore-insensitive key, with noise tokens (_n2t, _gate ...) dropped."""
    toks = [t for t in re.split(r"[_\W]+", name.lower()) if t and t not in NOISE_TOKENS]
    return "".join(toks)


# --------------------------------------------------------------------------- #
# Parsing
# --------------------------------------------------------------------------- #
@dataclass
class Port:
    name: str
    direction: str            # input / output / inout
    width: int | None         # None = parameterised / unknown


@dataclass
class Module:
    name: str
    file: Path
    line: int
    ports: list[Port] = field(default_factory=list)
    deps: set[str] = field(default_factory=set)
    empty: bool = False                      # ports only, no logic (skeleton)
    wip: bool = False                        # `// n2t: wip|skip|todo` pragma in file
    parse_ok: bool = True


def _blank(m: re.Match) -> str:
    return re.sub(r"[^\n]", " ", m.group(0))


def strip_comments(text: str) -> str:
    """Remove comments/strings but keep line numbers and offsets intact."""
    text = re.sub(r"/\*.*?\*/", _blank, text, flags=re.S)
    text = re.sub(r"//[^\n]*", _blank, text)
    return re.sub(r'"(?:\\.|[^"\\\n])*"', _blank, text)


def _balanced(s: str, i: int, open_: str = "(", close: str = ")") -> int:
    """s[i] == open_; return index just past the matching close (or -1)."""
    depth = 0
    for j in range(i, len(s)):
        if s[j] == open_:
            depth += 1
        elif s[j] == close:
            depth -= 1
            if depth == 0:
                return j + 1
    return -1


def _split_top(s: str) -> list[str]:
    out, depth, cur = [], 0, []
    for ch in s:
        if ch in "([{":
            depth += 1
        elif ch in ")]}":
            depth -= 1
        if ch == "," and depth == 0:
            out.append("".join(cur))
            cur = []
        else:
            cur.append(ch)
    out.append("".join(cur))
    return [x.strip() for x in out if x.strip()]


def _width(rng: str | None) -> int | None:
    if not rng:
        return 1
    m = re.fullmatch(r"\[\s*(\d+)\s*:\s*(\d+)\s*\]", rng.strip())
    return abs(int(m.group(1)) - int(m.group(2))) + 1 if m else None


_DIR = r"(input|output|inout)"
_NET = r"(?:wire|reg|logic|var|signed|unsigned|tri|supply0|supply1)"


def _parse_ansi(plist: str) -> list[Port] | None:
    ports, cur_dir, cur_w = [], None, 1
    for item in _split_top(plist):
        item = re.sub(r"=.*$", "", item, flags=re.S).strip()     # default values
        m = re.match(rf"^(?:{_DIR}\s+)?(?:{_NET}\s+)*(\[[^\]]*\](?:\s*\[[^\]]*\])*)?\s*"
                     rf"(?:{_NET}\s+)*([A-Za-z_]\w*)\s*(\[[^\]]*\])?$", item, re.S)
        if not m:
            return None
        d, rng, name = m.group(1), m.group(2), m.group(3)
        if d:
            cur_dir, cur_w = d, _width(rng)
        elif rng:
            cur_w = _width(rng)
        if cur_dir is None:
            return None                      # non-ANSI header: bare names
        ports.append(Port(name, cur_dir, cur_w))
    return ports


def _parse_nonansi(names: list[str], body: str) -> list[Port]:
    decl: dict[str, Port] = {}
    for m in re.finditer(rf"\b{_DIR}\b\s*(?:{_NET}\s+)*(\[[^\]]*\])?\s*([^;]+);", body):
        d, rng, rest = m.group(1), m.group(2), m.group(3)
        for nm in _split_top(rest):
            nm = re.sub(r"=.*$", "", nm).strip()
            if re.fullmatch(r"[A-Za-z_]\w*", nm):
                decl[nm] = Port(nm, d, _width(rng))
    return [decl[n] for n in names if n in decl]


# `// n2t: wip` (or skip) anywhere in the file, or a line that is just `// WIP`.
PRAGMA_STRICT = re.compile(r"//\s*n2t\s*:\s*(?:wip|skip|todo)\b|^\s*//\s*wip\s*$", re.I | re.M)


def scan_text(text: str, path: Path) -> list[Module]:
    clean = strip_comments(text)
    wip = bool(PRAGMA_STRICT.search(text))
    mods: list[Module] = []
    for m in re.finditer(r"\bmodule\s+(?:automatic\s+|static\s+)?([A-Za-z_]\w*)", clean):
        name = m.group(1)
        line = clean.count("\n", 0, m.start()) + 1
        i = m.end()
        mod = Module(name, path, line, wip=wip)
        # optional #( ... )
        j = re.compile(r"\s*").match(clean, i).end()
        if clean.startswith("#", j):
            k = clean.find("(", j)
            e = _balanced(clean, k) if k >= 0 else -1
            j = e if e > 0 else j
            j = re.compile(r"\s*").match(clean, j).end()
        end_hdr = -1
        plist = ""
        if clean.startswith("(", j):
            e = _balanced(clean, j)
            if e > 0:
                plist = clean[j + 1:e - 1]
                end_hdr = clean.find(";", e)
        else:
            end_hdr = clean.find(";", j)
        e_mod = clean.find("endmodule", end_hdr if end_hdr > 0 else i)
        if end_hdr < 0 or e_mod < 0:
            mod.parse_ok = False
            mods.append(mod)
            continue
        body = clean[end_hdr + 1:e_mod]
        ports = _parse_ansi(plist) if plist.strip() else []
        if ports is None:
            names = [p.strip() for p in _split_top(plist)]
            ports = _parse_nonansi(names, body)
        mod.ports = ports
        stripped = re.sub(rf"\b{_DIR}\b[^;]*;", "", body)
        stripped = re.sub(r"\b(wire|reg|logic)\b[^;]*;", "", stripped)    # bare decls only
        mod.empty = not stripped.strip()
        mod._body = body                          # type: ignore[attr-defined]
        mods.append(mod)
    return mods


@dataclass
class Project:
    modules: dict[str, list[Module]]              # name -> definitions (usually 1)
    files: dict[Path, list[Module]]
    incdirs: list[Path]
    mtimes: dict[Path, float]

    def find(self, name: str) -> Module | None:
        d = self.modules.get(name)
        return d[0] if d else None


def find_rtl(roots: list[Path], exclude: list[str] | None = None) -> list[Path]:
    exclude = exclude or []
    found: list[Path] = []
    for root in roots:
        root = Path(root)
        if root.is_file():
            found.append(root)
            continue
        for dp, dns, fns in os.walk(root):
            dns[:] = [d for d in dns if d.lower() not in SKIP_DIRS and not d.startswith(".")]
            for fn in fns:
                p = Path(dp) / fn
                if p.suffix.lower() not in RTL_EXT or TB_FILE.search(p.stem):
                    continue
                rel = p.as_posix()
                if any(re.search(x, rel) for x in exclude):
                    continue
                found.append(p)
    return sorted(set(found))


def find_files(roots: list[Path], exts: set[str], exclude: list[str] | None = None) -> list[Path]:
    """Like find_rtl but for arbitrary extensions (e.g. .asm); no testbench-name filter."""
    out: list[Path] = []
    for root in roots:
        root = Path(root)
        for dp, dns, fns in os.walk(root):
            dns[:] = [d for d in dns if d.lower() not in SKIP_DIRS and not d.startswith(".")]
            for fn in fns:
                p = Path(dp) / fn
                if p.suffix.lower() in exts and not any(re.search(x, p.as_posix())
                                                         for x in exclude or []):
                    out.append(p)
    return sorted(set(out))


def scan_project(files: list[Path]) -> Project:
    modules: dict[str, list[Module]] = {}
    per_file: dict[Path, list[Module]] = {}
    mt: dict[Path, float] = {}
    texts: dict[Path, str] = {}
    for f in files:
        try:
            t = f.read_text(errors="replace")
            mt[f] = f.stat().st_mtime
        except OSError:
            continue
        texts[f] = t
        ms = scan_text(t, f)
        per_file[f] = ms
        for m in ms:
            modules.setdefault(m.name, []).append(m)
    names = set(modules)
    for f, ms in per_file.items():
        clean = strip_comments(texts[f])
        for m in ms:
            body = getattr(m, "_body", clean)
            for n in names:
                if n == m.name:
                    continue
                if re.search(rf"\b{re.escape(n)}\s*(?:#\s*\([^;]*?\)\s*)?[A-Za-z_\\]\w*\s*"
                             rf"(?:\[[^\]]*\]\s*)?\(", body):
                    m.deps.add(n)
    incdirs = sorted({f.parent for f in files} | {f.parent for f in
                     (p for r in {f.parent for f in files} for p in r.glob("*.svh"))})
    return Project(modules, per_file, incdirs, mt)


def closure(proj: Project, top: str) -> tuple[list[Path], list[str]]:
    """Files needed to build `top` (+ names of instantiated-but-undefined modules)."""
    files: list[Path] = []
    missing: list[str] = []
    seen: set[str] = set()

    def visit(n: str):
        if n in seen:
            return
        seen.add(n)
        m = proj.find(n)
        if m is None:
            missing.append(n)
            return
        if m.file not in files:
            files.append(m.file)
        for d in sorted(m.deps):
            visit(d)

    visit(top)
    # packages / defines files are compiled first if present
    extra = [f for f in proj.files if f not in files and
             re.search(r"^\s*package\s", strip_comments(f.read_text(errors="replace")), re.M)]
    return extra + files, missing


# --------------------------------------------------------------------------- #
# Chip name -> module
# --------------------------------------------------------------------------- #
@dataclass
class Resolution:
    module: Module | None
    how: str = ""                      # "exact", "fuzzy", "config", "file" ...
    ambiguous: list[Module] = field(default_factory=list)


def resolve_module(chip: str, proj: Project, overrides: dict[str, str] | None = None) -> Resolution:
    overrides = overrides or {}
    if chip in overrides:
        m = proj.find(overrides[chip])
        return Resolution(m, "config") if m else Resolution(None, f"config names missing module "
                                                                   f"'{overrides[chip]}'")
    if chip in proj.modules:
        return Resolution(proj.modules[chip][0], "exact")
    key = norm(chip)
    cands = [ms[0] for n, ms in proj.modules.items() if norm(n) == key]
    if len(cands) == 1:
        return Resolution(cands[0], "fuzzy")
    if len(cands) > 1:
        exactish = [m for m in cands if m.name.lower() == chip.lower()]
        if len(exactish) == 1:
            return Resolution(exactish[0], "fuzzy")
        # several candidates: prefer the one whose file stem matches the chip
        by_file = [m for m in cands if norm(m.file.stem) == key]
        if len(by_file) == 1:
            return Resolution(by_file[0], "fuzzy")
        return Resolution(None, "ambiguous", cands)
    # file stem fallback: and.sv holding a single module named anything
    for f, ms in proj.files.items():
        if norm(f.stem) == key and len(ms) == 1:
            return Resolution(ms[0], "file")
    return Resolution(None, "missing")


# --------------------------------------------------------------------------- #
# Pin mapping
# --------------------------------------------------------------------------- #
ALIASES = {
    "in": ["in_", "inp", "din", "d", "i", "x", "data_in", "datain", "in_a", "a"],
    "out": ["out_", "o", "q", "y", "dout", "result", "res", "data_out", "dataout", "z"],
    "clk": ["clock", "clk_i", "clk_in", "ck", "clock_in", "clkin"],
    "reset": ["rst", "rst_i", "reset_in", "resetn", "rst_n", "res"],
    "load": ["ld", "load_en", "we", "wr", "write", "write_en", "wen"],
    "sel": ["s", "select", "sel_"],
    "address": ["addr", "address_in", "a"],
    "inM": ["in_m", "inm", "mem_in"],
    "outM": ["out_m", "outm", "mem_out"],
    "writeM": ["write_m", "writem", "wm", "mem_write", "we_m"],
    "addressM": ["address_m", "addressm", "addr_m", "mem_addr"],
    "instruction": ["instr", "inst", "ir"],
    "pc": ["pc_out", "pcout"],
    "keyboard": ["kbd", "key", "keyin"],
}


@dataclass
class PinMapping:
    mapping: dict[str, str] = field(default_factory=dict)      # hack pin -> port
    notes: list[str] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)
    tie0: list[str] = field(default_factory=list)              # extra inputs to hold at 0


def map_pins(chip: str, mod: Module, inputs: list[str], outputs: list[str], clocked: bool,
             user: dict[str, str], widths: dict[str, int] | None = None) -> PinMapping:
    r = PinMapping()
    ports = {p.name: p for p in mod.ports}
    if not mod.ports:
        if not mod.parse_ok:
            return r                                   # can't tell; let the simulator speak
        r.errors.append(f"module '{mod.name}' declares no ports")
        return r
    need: list[tuple[str, str]] = []                   # (hack pin, direction)
    if clocked:
        need.append(("clk", "input"))
    need += [(n, "input") for n in inputs if n != "clk"]
    need += [(n, "output") for n in outputs]
    used: set[str] = set()
    todo: list[tuple[str, str]] = []

    def free(p: Port, d: str) -> bool:
        return p.name not in used and (p.direction == d or p.direction == "inout")

    for pin, d in need:
        got = None
        if pin in user:
            if user[pin] in ports:
                got = ports[user[pin]]
                r.notes.append(f"{pin} -> {got.name} (n2t.toml)")
            else:
                r.errors.append(f"n2t.toml maps {pin} -> '{user[pin]}' but module "
                                f"'{mod.name}' has no such port")
                continue
        else:
            if pin in ports and free(ports[pin], d):
                got = ports[pin]
            if got is None:
                hits = [p for p in mod.ports if free(p, d) and norm(p.name) == norm(pin)]
                if len(hits) == 1:
                    got = hits[0]
                    r.notes.append(f"{pin} -> {got.name} (name match)")
            if got is None:
                for a in ALIASES.get(pin, []):
                    if a in ports and free(ports[a], d):
                        got = ports[a]
                        r.notes.append(f"{pin} -> {got.name} (alias)")
                        break
        if got is None:
            todo.append((pin, d))
        else:
            used.add(got.name)
            r.mapping[pin] = got.name
    # positional fallback, per direction, only when counts agree exactly
    for d in ("input", "output"):
        lefts = [p for p, dd in todo if dd == d]
        rights = [p for p in mod.ports if p.direction == d and p.name not in used]
        if lefts and len(lefts) == len(rights):
            for h, p in zip(lefts, rights):
                r.mapping[h] = p.name
                used.add(p.name)
                r.notes.append(f"{h} -> {p.name} (by position - add to n2t.toml to pin it down)")
            todo = [t for t in todo if t[1] != d]
    for pin, d in todo:
        have = [p.name for p in mod.ports if p.direction == d or p.direction == "inout"]
        near = difflib.get_close_matches(pin, have, n=2, cutoff=0.3)
        r.errors.append(
            f"missing {d} pin '{pin}' on module '{mod.name}' (its {d}s: "
            f"{', '.join(have) or 'none'}" + (f"; closest: {', '.join(near)}" if near else "")
            + f"). Rename it or add to n2t.toml:  [pins.{chip}]  {pin} = \"<port>\"")
    # widths
    for pin, port in r.mapping.items():
        w = (widths or {}).get(pin)
        pw = ports[port].width
        if w and pw and w != pw:
            r.errors.append(f"pin '{pin}' ({port}) is {pw} bit(s) wide on '{mod.name}', "
                            f"the Hack chip needs {w}")
    # inputs we know nothing about -> tie low so they never float to Z
    r.tie0 = [p.name for p in mod.ports if p.direction == "input" and p.name not in used]
    if r.tie0:
        r.notes.append(f"extra input port(s) held at 0: {', '.join(r.tie0)}")
    return r


# --------------------------------------------------------------------------- #
# Pre-flight diagnostics
# --------------------------------------------------------------------------- #
def keyword_problem(proj: Project, files: list[Path]) -> str | None:
    for f in files:
        for m in proj.files.get(f, []):
            if m.name in RESERVED:
                return (f"{f.name}:{m.line}: module is named '{m.name}', a reserved Verilog "
                        f"keyword (gate primitive). Rename it, e.g. '{m.name}_n2t' "
                        f"(n2t.toml / auto-discovery find it by name).")
    return None


# ============================================================================
# 4. Runner / CLI
# ============================================================================
FAILING = {"FAIL", "BUILD-FAIL", "PIN-ERROR", "TIMEOUT", "ERROR", "AMBIGUOUS"}
PROJECT_NAMES = {"01": "Boolean logic", "02": "Arithmetic", "03": "Memory",
                 "04": "Machine language", "05": "Computer"}
CONFIG_TEMPLATE = '''# n2t.toml - everything here is optional; auto-discovery covers the usual cases.

# rtl = ["1_logic_gates", "2_arithmetic"]   # default: scan the whole folder
# exclude = ["old/", "scratch"]             # regexes on the file path
# sim = "icarus"
# timeout = 300                             # seconds per test

# [modules]               # Hack chip name -> your module name
# And = "my_and_gate"

# [pins]                  # Hack pin -> your port name, for every chip
# in = "din"
# [pins.Mux]              # ... or for one chip only
# sel = "s"

# [probes]                # internal state read by CPU / Computer / Mult / Fill tests
# ARegister = "cpu.a_reg"
# DRegister = "cpu.d_reg"
# PC        = "cpu.pc_reg"
# RAM16K    = "memory.ram16k.mem[{i}]"
# ROM32K    = "rom.mem[{i}]"
'''


# --------------------------------------------------------------------------- #
# Terminal
# --------------------------------------------------------------------------- #
class Term:
    COL = {"PASS": "32;1", "WIP": "33", "TODO": "90"}

    def __init__(self, color: bool):
        self.color = color
        self.uni = "utf" in (getattr(sys.stdout, "encoding", "") or "").lower()
        if color and os.name == "nt":
            os.system("")                               # enable ANSI on Windows 10+
        u = self.uni
        self.bars = ("█", "▓", "▒", "░") if u else ("#", "x", "~", "-")
        self.vbar, self.hr, self.arrow, self.dot = ("│", "─", "→", "·") if u else ("|", "-", "->", ".")
        self.spin = "⠋⠙⠹⠸⠼⠴⠦⠧⠇⠏" if u else "|/-\\"
        self.width = max(60, min(shutil.get_terminal_size((100, 24)).columns, 110))

    def c(self, code: str, s: str) -> str:
        return f"\033[{code}m{s}\033[0m" if self.color else s

    def bold(self, s): return self.c("1", s)
    def dim(self, s): return self.c("90", s)

    BADGE = {"PASS": "30;42", "WIP": "30;43", "TODO": "90", "READY": "30;46"}

    def badge(self, st: str) -> str:
        """Fixed-width status label (no glyphs, so it can never collide with text)."""
        txt = {"BUILD-FAIL": "BUILD", "PIN-ERROR": "PINS", "AMBIGUOUS": "AMBIG", "TIMEOUT": "TIME"}.get(st, st)
        txt = f" {txt:^6} " if self.color else f"[{txt:^6}]"
        return self.c(self.BADGE.get(st, "97;41"), txt)

    def rule(self, title: str = "") -> str:
        if not title:
            return self.dim(self.hr * self.width)
        return (self.dim(self.hr * 2 + " ") + self.bold(title) + " "
                + self.dim(self.hr * max(2, self.width - len(title) - 4)))

    def paint(self, ln: str) -> str:
        """Colour the interesting bits of a failure line."""
        if not self.color:
            return ln
        ln = re.sub(r"\bgot (\S+?)(?=,|;|$|\s)", lambda m: "got " + self.c("31;1", m.group(1)), ln)
        ln = re.sub(r"\bwant (\S+?)(?=,|;|$|\s)", lambda m: "want " + self.c("32;1", m.group(1)), ln)
        ln = re.sub(r"^(\s*row \d+)", lambda m: self.c("1", m.group(1)), ln)
        ln = re.sub(r"(inputs:)(.*?)(\s+->|\s+→|$)",
                    lambda m: self.dim(m.group(1)) + self.c("36", m.group(2)) + m.group(3), ln)
        ln = re.sub(r"(\[after \w+\])", lambda m: self.dim(m.group(1)), ln)
        return self.c("33", ln) if ln.lstrip().startswith("hint:") else ln


def rel(p: Path | str) -> str:
    try:
        return Path(p).resolve().relative_to(HERE).as_posix()
    except ValueError:
        return str(p)


class Live:
    """One self-erasing status line (only on a real terminal)."""

    def __init__(self, term: Term, enabled: bool):
        self.t, self.on, self.i, self.shown = term, enabled, 0, False

    def show(self, text: str) -> None:
        if not self.on:
            return
        self.i += 1
        line = f" {self.t.spin[self.i % len(self.t.spin)]} {text}"
        sys.stdout.write("\r\033[K" + self.t.dim(line[: self.t.width - 1]))
        sys.stdout.flush()
        self.shown = True

    def clear(self) -> None:
        if self.shown:
            sys.stdout.write("\r\033[K")
            sys.stdout.flush()
            self.shown = False


# --------------------------------------------------------------------------- #
# Tests: official files + built-in golden-model checks
# --------------------------------------------------------------------------- #
@dataclass
class TestFile:
    path: Path
    stem: str
    top: str
    clocked: bool
    inputs: list[str]
    outputs: list[str]
    widths: dict[str, int]
    is_model: bool
    project: str
    sv: bool = False                             # your own SystemVerilog testbench (--sv)
    sv_top: str = ""

    @property
    def module(self) -> str:                    # python module cocotb imports
        return "run_tests" if self.is_model else self.stem

    @property
    def label(self) -> str:
        n = self.stem[5:] if self.stem.startswith("test_") else self.stem
        return self.top if (self.is_model or self.sv) else n

    @property
    def kind(self) -> str:
        return "model" if self.is_model else "sv" if self.sv else "official"

    @property
    def top_project(self) -> str:
        return self.project.split("/")[0]


def discover_tests(tests_dir: Path) -> tuple[list[TestFile], list[str]]:
    tests, warns = [], []
    for f in sorted(tests_dir.rglob("test_*.py")):
        if "__pycache__" in f.parts:
            continue
        src = f.read_text(errors="replace")
        m = re.search(r'^TOP\s*=\s*["\'](\w+)["\']', src, re.M)
        if not m:
            warns.append(f"{rel(f)}: no `TOP = \"Chip\"` line - skipped")
            continue
        top = m.group(1)
        clocked = bool(re.search(r"^CLOCKED\s*=\s*True", src, re.M))
        project = f.parent.relative_to(tests_dir).as_posix() or "."
        ins = list(dict.fromkeys(re.findall(r'\.set\(\s*"([A-Za-z_]\w*)"', src)))
        ck = re.search(r"^CHECKED\s*=\s*\[(.*?)\]", src, re.M | re.S)
        outs = [x for x in re.findall(r"['\"]([^'\"]+)['\"]", ck.group(1))
                if "[" not in x] if ck else []
        ins = [i for i in ins if i not in outs and i not in PROBES]   # PC, ARegister... are internal
        pins = pins_of(top)
        widths = {n: w for n, w in pins[0] + pins[1]} if pins else {}
        tests.append(TestFile(f, f.stem, top, clocked, ins, outs, widths, False, project))
    seen: set[str] = set()                       # one built-in model check per modelled chip
    for t in list(tests):
        pins = pins_of(t.top)
        if pins and t.top not in seen:
            seen.add(t.top)
            tests.append(TestFile(Path(__file__).resolve(), f"model_{t.top}", t.top, pins[2],
                                  [n for n, _ in pins[0]], [n for n, _ in pins[1]],
                                  {n: w for n, w in pins[0] + pins[1]}, True, t.project))
    return tests, warns


def load_config(path: Path) -> tuple[dict, str | None]:
    if not path.exists():
        return {}, None
    try:
        import tomllib                                    # py>=3.11
    except ModuleNotFoundError:
        try:
            import tomli as tomllib                       # type: ignore
        except ModuleNotFoundError:
            return {}, f"{path.name} ignored: needs Python 3.11+ or `pip install tomli`"
    try:
        return tomllib.loads(path.read_text(encoding="utf-8")), None
    except Exception as e:                                # noqa: BLE001
        return {}, f"{path.name} is not valid TOML ({e}) - ignored"


# --------------------------------------------------------------------------- #
# Planning: everything decidable before the simulator starts
# --------------------------------------------------------------------------- #
@dataclass
class Plan:
    test: TestFile
    status: str = "RUN"                  # RUN or a final status
    detail: str = ""
    module: Module | None = None
    sources: list[Path] = field(default_factory=list)
    env: dict[str, str] = field(default_factory=dict)
    notes: list[str] = field(default_factory=list)
    secs: float = 0.0
    log: str = ""
    sv_top: str = ""
    fast: bool = False                  # long clocked test -> use the self-clocking wrapper
    cached: bool = False                # passed before with identical inputs -> not re-run


ASM_FILES: list[Path] = []


def find_programs(t: TestFile) -> tuple[dict[str, str], str]:
    """Tests that `load_rom("X.asm")` use *your* X.asm (found anywhere in the project)."""
    if t.is_model:
        return {}, ""
    names = re.findall(r'load_rom\(\s*"([^"]+\.asm)"', t.path.read_text(errors="replace"))
    found: dict[str, str] = {}
    for name in names:
        mine = [f for f in ASM_FILES if f.name == name] or \
               [f for f in ASM_FILES if f.name.lower() == name.lower()]
        if mine:
            found[name] = str(mine[0])
            continue
        stub = t.path.parent / name
        real = stub.exists() and any(
            ln.split("//")[0].strip() for ln in stub.read_text(errors="replace").splitlines())
        if not real:
            return {}, f"write {name} (not found outside tests/; put it anywhere in the project)"
    return found, ""


def make_plan(t: TestFile, proj: Project, cfg: dict, cache: dict) -> Plan:
    p = Plan(t)
    if t.top not in cache:
        cache[t.top] = resolve_module(t.top, proj, cfg.get("modules", {}))
    res: Resolution = cache[t.top]
    if res.module is None:
        if res.how == "ambiguous":
            p.status = "AMBIGUOUS"
            p.detail = ("several modules could be '%s': %s. Pick one in n2t.toml: [modules] %s = \"...\""
                        % (t.top, ", ".join(f"{m.name} ({rel(m.file)})" for m in res.ambiguous), t.top))
        else:
            p.status = "TODO"
            p.detail = res.how if res.how not in ("missing", "") else f"no module for {t.top} yet"
        return p
    m = res.module
    p.module = m
    if res.how in ("fuzzy", "file"):
        p.notes.append(f"{t.top} -> module {m.name} ({res.how} match)")
    if m.wip:
        p.status, p.detail = "WIP", "// n2t: wip marker"
        return p
    if m.empty and m.parse_ok:
        p.status, p.detail = "WIP", "empty module (no logic yet)"
        return p
    files, _missing = closure(proj, m.name)
    p.sources = files
    kw = keyword_problem(proj, files)
    if kw:
        p.status, p.detail = "BUILD-FAIL", kw
        return p
    deps_wip = [d for d in sorted(m.deps) if proj.find(d) and
                (proj.find(d).wip or (proj.find(d).empty and proj.find(d).parse_ok))]
    if deps_wip:
        p.status, p.detail = "WIP", f"waits on unfinished: {', '.join(deps_wip)}"
        return p
    asm_env, asm_todo = find_programs(t)
    if asm_todo:
        p.status, p.detail = "TODO", asm_todo
        return p
    pin_cfg = cfg.get("pins", {})
    user_pins = {k: v for k, v in pin_cfg.items() if isinstance(v, str)}
    if isinstance(pin_cfg.get(t.top), dict):
        user_pins.update(pin_cfg[t.top])
    pm = map_pins(t.top, m, t.inputs, t.outputs, t.clocked, user_pins, t.widths)
    if pm.errors:
        p.status, p.detail = "PIN-ERROR", "\n".join(pm.errors)
        return p
    p.notes += pm.notes
    env = {"N2T_PIN_MAP": json.dumps({k: v for k, v in pm.mapping.items() if k != v}),
           "N2T_TIE0": json.dumps(pm.tie0)}
    if t.is_model:
        env["N2T_MODEL"] = t.top
    if asm_env:
        env["N2T_ASM"] = json.dumps(asm_env)
    if cfg.get("probes"):
        env["N2T_PROBES"] = json.dumps(cfg["probes"])
    if cfg.get("ram_map"):
        env["N2T_RAM_MAP"] = json.dumps(cfg["ram_map"])
    p.env = env
    if t.clocked or t.top in ("Computer", "CPU"):
        src = t.path.read_text(errors="replace")
        p.fast = any(int(n) >= 1000 for n in re.findall(r"ticktock\((\d+)\)", src))
    return p


# --------------------------------------------------------------------------- #
# The model check cocotb runs (selected via $N2T_MODEL) - lives here so no extra files
# --------------------------------------------------------------------------- #
if cocotb is not None:
    @cocotb.test()
    async def model_check(dut):
        """Golden-model check for the chip named in $N2T_MODEL (set by run_tests.py)."""
        await run(dut, os.environ["N2T_MODEL"])


# --------------------------------------------------------------------------- #
# Worker: build + one test module, in its own process (so it can be killed)
# --------------------------------------------------------------------------- #
def make_wrapper(mod: str, ports: list, clk: str) -> str:
    """Verilog top that wraps `mod` and can free-run N clock cycles on its own (see Bench.ticktock)."""
    decl, conn = [], []
    for n, d, w in ports:
        rng = f"[{w - 1}:0] " if w and w > 1 else ""
        decl.append(f"    {d} wire {rng}{n}")
        conn.append(f".{n}({'n2t_clk_i' if n == clk else n})")
    decl += ["    input wire n2t_go", "    input wire [31:0] n2t_n"]
    return ("`timescale 1ns/1ps\nmodule n2t_top (\n" + ",\n".join(decl) + "\n);\n"
            "  reg n2t_gen = 0, n2t_auto = 0;\n"
            f"  wire n2t_clk_i = n2t_auto ? n2t_gen : {clk};\n"
            f"  {mod} n2t_dut ({', '.join(conn)});\n"
            "  always @(posedge n2t_go) begin\n"
            f"    n2t_gen = {clk}; n2t_auto = 1;\n"
            "    repeat (n2t_n) begin #1 n2t_gen = 1; #1 n2t_gen = 0; end\n"
            "    n2t_auto = 0;\n  end\nendmodule\n")


def worker(jobfile: str) -> int:
    job = json.loads(Path(jobfile).read_text())
    out: dict = {"phase": "build", "ok": False, "tests": []}

    def save():
        Path(job["result"]).write_text(json.dumps(out))

    try:
        from cocotb_tools.runner import get_runner
    except Exception as e:                                # noqa: BLE001
        out["error"] = f"cannot import cocotb: {e}"
        save()
        print(out["error"])
        return 1
    os.environ.update(job["env"])
    runner = get_runner(job["sim"])
    bdir = Path(job["build_dir"])
    sources, top = [Path(s) for s in job["sources"]], job["top"]
    if job.get("wrap"):                                   # long-running clocked test: fast clock
        w = bdir / "n2t_top.sv"
        w.write_text(make_wrapper(job["top"], job["wrap"]["ports"], job["wrap"]["clk"]))
        sources.append(w)
        top = "n2t_top"
    try:
        runner.build(sources=sources,
                     includes=[Path(i) for i in job["incdirs"]],
                     hdl_toplevel=top, build_dir=bdir, always=True,
                     waves=job["waves"], timescale=("1ns", "1ps"),
                     build_args=["-g2012"])
    except BaseException as e:                            # noqa: BLE001
        out["error"] = f"{type(e).__name__}: {e}"
        save()
        print(out["error"])
        return 1
    out["phase"] = "test"
    save()
    xml = bdir / "results.xml"
    try:
        runner.test(hdl_toplevel=top, test_module=job["module"], test_dir=job["test_dir"],
                    build_dir=bdir, results_xml=str(xml), waves=job["waves"],
                    timescale=("1ns", "1ps"), extra_env=job["env"])
    except BaseException as e:                            # noqa: BLE001
        out["error"] = f"{type(e).__name__}: {e}"
    try:
        for tc in ET.parse(xml).getroot().iter("testcase"):
            bad = tc.find("failure")
            if bad is None:
                bad = tc.find("error")
            msg = (bad.get("message") or bad.text or "") if bad is not None else ""
            out["tests"].append({"name": tc.get("name"), "msg": msg,
                                 "ok": bad is None and tc.find("skipped") is None})
    except Exception as e:                                # noqa: BLE001
        out.setdefault("error", f"no results produced ({e})")
    out["ok"] = bool(out["tests"]) and all(t["ok"] for t in out["tests"])
    out["phase"] = "done"
    save()
    return 0 if out["ok"] else 1


def kill_tree(proc: subprocess.Popen) -> None:
    try:
        if os.name == "nt":
            subprocess.run(["taskkill", "/F", "/T", "/PID", str(proc.pid)], capture_output=True)
        else:
            os.killpg(os.getpgid(proc.pid), signal.SIGKILL)
    except Exception:                                     # noqa: BLE001
        try:
            proc.kill()
        except Exception:                                 # noqa: BLE001
            pass


RUNNING: set[subprocess.Popen] = set()
ACTIVE: dict[int, str] = {}                               # job id -> chip label (for the live line)

ERR_PAT = re.compile(r"(error|syntax|unknown module|unable to bind|not a port|undefined|"
                     r"undeclared|cannot be|port .* not|Unresolved|Failed to|No such file)", re.I)


def tail(s: str, n: int) -> str:
    return "\n".join(s.strip().splitlines()[-n:])


def compile_errors(log: str) -> list[str]:
    seen, out = set(), []
    for ln in log.splitlines():
        if ln.startswith(("make", "+")) or "warning" in ln.lower() and "error" not in ln.lower():
            continue
        if ERR_PAT.search(ln) and ln.strip() not in seen and "RuntimeError" not in ln \
                and "error(s) during" not in ln:
            seen.add(ln.strip())
            out.append(re.sub(re.escape(str(HERE)) + r"[\\/]", "", ln.strip()))
    blob = "\n".join(out)
    hints = []
    if "syntax error" in blob:
        hints.append("hint: 'syntax error' right after a module name often means the name is a "
                     "Verilog keyword (and/or/not/xor/buf...) - use e.g. and_n2t")
    if "Unknown module type" in blob:
        hints.append("hint: you instantiate a module that doesn't exist (or isn't in a scanned "
                     "folder) - check the spelling")
    if re.search(r"not a port|port .* not", blob, re.I):
        hints.append("hint: a port name in one of your instantiations doesn't match the module")
    if re.search(r"Unable to bind|undeclared", blob, re.I):
        hints.append("hint: an identifier is used but never declared (typo / missing wire)")
    return out[:6] + hints


def friendly(msg: str) -> str:
    lines = [l for l in msg.splitlines() if l.strip()]
    return "\n".join([l for l in lines if not l.lstrip().startswith(("File ", "Traceback"))][:30])


def run_job(plan: Plan, args, incdirs: list[Path]) -> Plan:
    t = plan.test
    bdir = args.build_dir / t.stem
    shutil.rmtree(bdir, ignore_errors=True)
    bdir.mkdir(parents=True, exist_ok=True)
    jobf, resf, logf = bdir / "job.json", bdir / "result.json", bdir / "run.log"
    plan.log = rel(logf)
    env = dict(plan.env)
    for k in ("HACK_MAX_REPEAT", "HACK_RAM_KBD", "N2T_SEED", "N2T_RANDOM", "N2T_STEPS", "N2T_FULL",
              "COCOTB_LOG_LEVEL"):
        if k in os.environ:
            env[k] = os.environ[k]
    env["N2T_MAX_SHOWN"] = str(args.rows)
    wrap = None
    if plan.fast and args.sim == "icarus":
        pm = json.loads(env.get("N2T_PIN_MAP", "{}"))
        ports = [(q.name, q.direction, q.width) for q in plan.module.ports]
        if ports and all(d in ("input", "output") and w for _, d, w in ports):
            wrap = {"ports": ports, "clk": pm.get("clk", "clk")}
    jobf.write_text(json.dumps({
        "wrap": wrap, "sim": args.sim, "top": plan.module.name, "sources": [str(s) for s in plan.sources],
        "incdirs": [str(i) for i in incdirs], "build_dir": str(bdir), "module": t.module,
        "test_dir": str(t.path.parent), "env": env, "waves": args.waves, "result": str(resf)}))
    kw = {"start_new_session": True} if os.name != "nt" else \
        {"creationflags": subprocess.CREATE_NEW_PROCESS_GROUP}
    jid = id(plan)
    ACTIVE[jid] = t.top
    t0 = time.time()
    with open(logf, "w", encoding="utf-8", errors="replace") as lf:
        proc = subprocess.Popen([sys.executable, "-u", str(Path(__file__).resolve()),
                                 "--_job", str(jobf)], stdout=lf, stderr=subprocess.STDOUT,
                                cwd=str(HERE), **kw)
        RUNNING.add(proc)
        try:
            proc.wait(timeout=args.timeout)
            timed_out = False
        except subprocess.TimeoutExpired:
            kill_tree(proc)
            proc.wait()
            timed_out = True
        finally:
            RUNNING.discard(proc)
            ACTIVE.pop(jid, None)
    plan.secs = time.time() - t0
    log = logf.read_text(errors="replace")
    if timed_out:
        plan.status = "TIMEOUT"
        plan.detail = (f"no result after {args.timeout:g}s - usually a combinational loop (an output "
                       f"feeding its own input) or a missing clock. Raise with --timeout.")
        return plan
    try:
        res = json.loads(resf.read_text())
    except Exception:                                     # noqa: BLE001
        plan.status, plan.detail = "ERROR", "runner crashed:\n" + tail(log, 10)
        return plan
    if res["phase"] == "build":
        plan.status = "BUILD-FAIL"
        plan.detail = "\n".join(compile_errors(log)) or tail(log, 8)
        return plan
    bad = [x for x in res["tests"] if not x["ok"]]
    if not res["tests"]:
        plan.status, plan.detail = "ERROR", (res.get("error", "") + "\n" + tail(log, 8)).strip()
    elif bad:
        plan.status = "FAIL"
        plan.detail = "\n".join(friendly(x["msg"] or "(no message)") for x in bad)
    else:
        plan.status = "PASS"
    return plan


# --------------------------------------------------------------------------- #
# --sv: also run *your own* SystemVerilog testbenches (tests/*.sv, *_tb.sv ...)
# --------------------------------------------------------------------------- #
TB_DIRS = {"tests", "test", "tb", "testbench", "testbenches"}
SV_BAD = re.compile(r"\b(error|assertion|assert|fail(?:ed|ure)?|mismatch)\b", re.I)
SV_OK = re.compile(r"\b(0|no|zero)\s+(errors?|failures?|assertion)", re.I)


def find_tb(roots: list[Path], skip: Path) -> list[Path]:
    out: list[Path] = []
    skip_dirs = SKIP_DIRS - TB_DIRS
    for root in roots:
        for dp, dns, fns in os.walk(root):
            dns[:] = [d for d in dns if d.lower() not in skip_dirs and not d.startswith((".", "_"))
                      and Path(dp, d).resolve() != skip.resolve()]
            in_tb = any(part.lower() in TB_DIRS for part in Path(dp).relative_to(root).parts)
            for fn in fns:
                p = Path(dp) / fn
                if p.suffix.lower() in RTL_EXT and (in_tb or TB_FILE.search(p.stem)):
                    out.append(p)
    return sorted(set(out))


def discover_sv(tbs: list[Path], proj_tb: Project, tests: list[TestFile]) -> list[TestFile]:
    chips = {}
    for t in tests:
        chips.setdefault(norm(t.top), t)
    found = []
    for f in tbs:
        tops = [m for m in proj_tb.files.get(f, []) if not m.ports and m.parse_ok]
        if not tops:
            continue
        key = norm(re.sub(r"^(test|tb)[_\-]|[_\-](tb|test|testbench)$", "", f.stem, flags=re.I))
        chip = chips.get(key)
        if chip is None:
            continue
        found.append(TestFile(f, f"sv_{f.stem}", chip.top, False, [], [], {}, False, chip.project,
                              True, tops[0].name))
    return found


def run_sv(plan: Plan, args, incdirs: list[Path]) -> Plan:
    t = plan.test
    bdir = args.build_dir / t.stem
    shutil.rmtree(bdir, ignore_errors=True)
    bdir.mkdir(parents=True, exist_ok=True)
    vvp, logf = bdir / "tb.vvp", bdir / "run.log"
    plan.log = rel(logf)
    jid = id(plan)
    ACTIVE[jid] = t.top
    t0 = time.time()
    try:
        cmd = ["iverilog", "-g2012", "-s", plan.sv_top, "-o", str(vvp)] + \
              [f"-I{i}" for i in incdirs] + [str(s) for s in plan.sources]
        c = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        text = (c.stdout + c.stderr)
        if c.returncode != 0:
            logf.write_text(text)
            plan.status = "BUILD-FAIL"
            plan.detail = "\n".join(l.replace(str(HERE) + os.sep, "") for l in text.splitlines()[:5])
            return plan
        try:
            r = subprocess.run(["vvp", str(vvp)], capture_output=True, text=True, timeout=args.timeout)
        except subprocess.TimeoutExpired:
            plan.status, plan.detail = "TIMEOUT", f"your testbench did not finish within {args.timeout:g}s"
            return plan
        out = r.stdout + r.stderr
        logf.write_text(out)
        bad = [l.strip() for l in out.splitlines() if SV_BAD.search(l) and not SV_OK.search(l)]
        if bad or r.returncode != 0:
            plan.status = "FAIL"
            head = f"{len(bad)} error line(s) from your testbench:" if bad else f"vvp exit code {r.returncode}"
            more = [f"... and {len(bad) - args.rows} more"] if len(bad) > args.rows else []
            plan.detail = "\n".join([head] + bad[: args.rows] + more)
        else:
            plan.status = "PASS"
        return plan
    finally:
        plan.secs = time.time() - t0
        ACTIVE.pop(jid, None)


_CACHE_LOCK = threading.Lock()
_ENV_KEYS = ("HACK_MAX_REPEAT", "HACK_RAM_KBD", "N2T_SEED", "N2T_RANDOM", "N2T_STEPS", "N2T_FULL")


def cache_key(plan: Plan, args) -> str:
    """Hash of everything that can change a result: runner, test + data files, RTL sources, settings."""
    h = hashlib.sha256()
    h.update(Path(__file__).read_bytes())
    if plan.test.sv or plan.test.path.suffix != ".py":
        h.update(plan.test.path.read_bytes())
    tdir = plan.test.path.parent
    for f in sorted(tdir.rglob("*")) if (not plan.test.is_model and not plan.test.sv and tdir != HERE) else []:
        if f.is_file() and f.suffix not in (".pyc", ".xml", ".log") and "__pycache__" not in f.parts:
            h.update(f.as_posix().encode() + f.read_bytes())
    for s in sorted(set(plan.sources)):
        h.update(s.as_posix().encode() + s.read_bytes())
    for v in plan.env.values():                           # e.g. your Mult.asm / Fill.asm
        for part in re.findall(r"[^\"{},:\s]+\.(?:asm|hack|tst|cmp)", str(v)):
            q = Path(part)
            if q.is_file():
                h.update(q.read_bytes())
    h.update(json.dumps([plan.env, {k: os.environ.get(k) for k in _ENV_KEYS}, args.sim,
                         plan.sv_top, plan.module.name if plan.module else ""], sort_keys=True).encode())
    return h.hexdigest()[:20]


def _cache_io(path: Path, update: tuple[str, str] | None = None) -> dict:
    with _CACHE_LOCK:
        try:
            data = json.loads(path.read_text())
        except Exception:                                 # noqa: BLE001
            data = {}
        if update:
            data[update[0]] = update[1]
            try:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(json.dumps(data))
            except OSError:
                pass
        return data


def execute(plan: Plan, args, incdirs: list[Path]) -> Plan:
    use = not getattr(args, "fresh", False) and not args.waves
    key = stem = None
    cpath = args.build_dir / "cache.json"
    if use:
        try:
            key, stem = cache_key(plan, args), plan.test.stem + ("@sv" if plan.sv_top else "")
            if _cache_io(cpath).get(stem) == key:
                plan.status, plan.detail, plan.secs, plan.cached = "PASS", "", 0.0, True
                return plan
        except OSError:
            key = None
    run_sv(plan, args, incdirs) if plan.sv_top else run_job(plan, args, incdirs)
    if key and plan.status == "PASS":
        _cache_io(cpath, (stem, key))
    return plan


# --------------------------------------------------------------------------- #
# Selection
# --------------------------------------------------------------------------- #
def select(tests: list[TestFile], pats: list[str], skip: list[str], quick: bool,
           only_models: bool, resolved: dict) -> list[TestFile]:
    def keys(t: TestFile) -> set[str]:
        ks = {norm(t.top), norm(t.label), norm(t.stem)}
        r = resolved.get(t.top)
        if r is not None and r.module is not None:
            ks |= {norm(r.module.name), norm(r.module.file.stem)}
        return ks

    def matches(pat: str, group: list[TestFile]) -> list[TestFile]:
        pl = pat.lower().replace("\\", "/")
        mp = re.fullmatch(r"p?0*(\d+)([a-z]?)", pl)
        if mp:
            pref = f"{int(mp.group(1)):02d}"
            return [t for t in group if t.project == pref or (t.project.startswith(pref + "/")
                    and (not mp.group(2) or t.project.endswith("/" + mp.group(2))))]
        if "/" in pl or pl.endswith(".py"):
            return [t for t in group if pl in t.path.as_posix().lower()]
        n = norm(pat)
        exact = [t for t in group if n and n in keys(t)]
        return exact or [t for t in group if n and any(n in k for k in keys(t))]

    out = tests
    if quick:
        out = [t for t in out if not t.is_model]
    if only_models:
        out = [t for t in out if t.is_model]
    if pats:
        sel: list[TestFile] = []
        for p in pats:
            sel += matches(p, out)
        out = [t for t in out if t in sel]
    for p in skip:
        bad = {id(t) for t in matches(p, out)}
        out = [t for t in out if id(t) not in bad]
    return out


# --------------------------------------------------------------------------- #
# Groups = one row per chip (official + model results folded together)
# --------------------------------------------------------------------------- #
@dataclass
class Group:
    project: str
    top: str
    plans: list[Plan]

    @property
    def label(self) -> str:
        names = {p.test.label for p in self.plans if not p.test.is_model and not p.test.sv}
        return next(iter(names)) if len(names) == 1 and next(iter(names)) != self.top else self.top

    @property
    def module(self) -> Module | None:
        return next((p.module for p in self.plans if p.module), None)

    @property
    def status(self) -> str:
        sts = [p.status for p in self.plans]
        bad = [s for s in sts if s in FAILING]
        if bad:
            return bad[0]
        for s in ("RUN", "WIP", "TODO"):
            if s in sts:
                return s
        return "PASS"

    @property
    def secs(self) -> float:
        return max((p.secs for p in self.plans), default=0.0)

    @property
    def pending(self) -> bool:
        return any(p.status == "RUN" for p in self.plans)

    @property
    def where(self) -> str:
        m = self.module
        return f"{m.name} {rel(m.file)}:{m.line}" if m else ""


CANON = ("Not And Or Xor Mux DMux Not16 And16 Or16 Mux16 Or8Way Mux4Way16 Mux8Way16 DMux4Way DMux8Way "
         "HalfAdder FullAdder Add16 Inc16 ALU Bit Register RAM8 RAM64 RAM512 RAM4K RAM16K PC "
         "Mult FillAutomatic Fill Memory CPU Computer").split()


def make_groups(plans: list[Plan]) -> list[Group]:
    by: dict[tuple, list[Plan]] = {}
    for p in plans:
        by.setdefault((p.test.project, p.test.top), []).append(p)
    gs = [Group(k[0], k[1], v) for k, v in by.items()]
    order = {c: i for i, c in enumerate(CANON)}
    return sorted(gs, key=lambda g: (g.project.split("/")[0], order.get(g.label, 999), g.label.lower()))


def clip(term: Term, ln: str, pad: int = 6) -> str:
    lim = term.width - pad
    return ln if len(ln) <= lim else ln[: lim - 1] + ("…" if term.uni else "~")


def wrapped(term: Term, ln: str, prefix: str, indent: int = 2, first_room: int | None = None) -> list[str]:
    """Wrap one message to the terminal width (never clip) -> list of printable lines."""
    import textwrap
    # keep "got X," / "want X" / "a=1" / "b:" glued to their values so a value never lands alone on a line
    ln = re.sub(r"\b(got|want) ", lambda m: m.group(1) + "\u00a0", ln)
    ln = re.sub(r"(\w+[:=]) (?=\S)", lambda m: m.group(1) + "\u00a0", ln)
    ln = re.sub(r"(\w+) (→|->) ", lambda m: m.group(1) + "\u00a0" + m.group(2) + "\u00a0", ln)
    room = max(30, term.width - len(re.sub(r"\x1b\[[0-9;]*m", "", prefix)) - indent - 1)
    parts = textwrap.wrap(ln, first_room or room, break_long_words=True, break_on_hyphens=False,
                          subsequent_indent="  ", replace_whitespace=False) or [""]
    if first_room and len(parts) > 1:                 # re-wrap the rest at full width
        rest = textwrap.wrap(" ".join(parts[1:]), room, subsequent_indent="  ") or []
        parts = parts[:1] + rest
    return [x.replace("\u00a0", " ") for x in parts]


def pretty_line(term: Term, ln: str) -> str:
    ln = ln.replace("  ->  ", f" {term.arrow} ").replace("inputs: ", "")
    if len(ln) > term.width - 6:                      # long binary words -> hex so got/want stay visible
        ln = re.sub(r"\b[01]{16}\b", lambda m: f"0x{int(m.group(0), 2):04x}", ln)
    return term.paint(ln)


def chip_row(term: Term, g: Group, status: str | None = None) -> str:
    """` PASS   And          and_n2t          1_logic_gates/and_n2t.sv:1        0.9s`"""
    m = g.module
    st = status or g.status
    room = max(10, term.width - 1 - 8 - 15 - 19 - 8)
    if m and st != "WIP":
        mod, info = m.name, f"{rel(m.file)}:{m.line}"
    elif m:
        mod, info = m.name, g.plans[0].detail.splitlines()[0] if g.plans else ""
    else:
        mod, info = "-", (g.plans[0].detail.splitlines() or [""])[0] if g.plans else ""
    if len(info) > room:
        info = "…" + info[-(room - 1):] if st != "WIP" else info[: room - 1] + "…"
    cached = bool(g.plans) and all(q.cached for q in g.plans) and not status
    secs = "cached" if cached else (f"{g.secs:5.1f}s" if g.secs and not status else "")
    tcol = "90" if (not g.secs or cached) else ("32" if g.secs < 3 else ("33" if g.secs < 15 else "31;1"))
    shown = f"{info:<{room}}"
    if st != "WIP" and ":" in info:                       # dim directory, brighter file name
        d, _, f = shown.rpartition("/")
        shown = term.dim(d + "/" if d else "") + term.c("37", f) if d else term.c("37", shown)
    else:
        shown = term.c("33" if st == "WIP" else "90", shown)
    return (f" {term.badge(st)} {term.c('1;97', f'{g.label[:14]:<14}')} {term.c('36', f'{mod[:18]:<18}')} "
            f"{shown} {term.c(tcol, secs)}")


def print_failure(term: Term, g: Group, verbose: bool) -> None:
    bar = "          " + term.c("31", term.vbar) + " "
    print(chip_row(term, g))
    fails = [p for p in g.plans if p.status in FAILING]
    official_bad = any(p.status == "FAIL" and not p.test.is_model for p in fails)
    shown: list[Plan] = []
    also_model: Plan | None = None
    seen: set[str] = set()
    for p in fails:
        if p.detail in seen:                          # same cause reported by official + model
            continue
        seen.add(p.detail)
        if p.test.is_model and official_bad and not verbose:
            also_model = p
        else:
            shown.append(p)
    for p in shown:
        tag = ""
        if p.test.is_model:
            tag = " [model check: your chip vs a Python reference]"
        elif p.test.sv:
            tag = " [your SV testbench]"
        elif len({q.test.label for q in g.plans if not q.test.is_model and not q.test.sv}) > 1:
            tag = f" [{p.test.label}]"
        lines = p.detail.splitlines()
        head = term.c("31;1", p.status) + term.dim(tag)
        if lines:
            hw = len(p.status) + len(tag) + 2
            w = wrapped(term, lines[0], bar, 0, max(30, term.width - 11 - hw))
            print(bar + head + "  " + term.paint(w[0]))
            for extra in w[1:]:
                print(bar + "  " + term.paint(extra))
            lines = lines[1:]
        else:
            print(bar + head)
        for ln in lines:
            ln = pretty_line(term, ln)
            for k, seg in enumerate(wrapped(term, ln, bar)):
                print(bar + "  " + ("  " if k else "") + seg)
        if verbose:
            for n in p.notes:
                print(bar + term.dim("note: " + n))
    if also_model is not None:
        m = re.search(r"(\d+) mismatch\(es\) in (\d+) checks", also_model.detail)
        print(bar + term.dim("model check fails too" + (f" ({m.group(1)} of {m.group(2)} vectors)" if m else "")
                             + "  (-v for details)"))
    logp = next((p.log for p in shown + ([also_model] if also_model else []) if p.log and
                 p.status != "PIN-ERROR"), "")
    tf = next((p.test for p in shown if not p.test.is_model and not p.test.sv), None) or \
        (shown[0].test if shown else None)
    where = []
    if tf is not None and not tf.is_model:
        where.append(f"test: {rel(tf.path)}")
    if logp:
        where.append(f"log: {logp}")
    if where:
        print(bar + term.dim("   ".join(where)))


def wrap(term: Term, toks: list[tuple[str, int]], indent: int) -> list[str]:
    lines, cur, n = [], [], indent
    for text, ln in toks:
        if cur and n + ln + 2 > term.width:
            lines.append(" " * indent + "  ".join(cur))
            cur, n = [], indent
        cur.append(text)
        n += ln + 2
    if cur:
        lines.append(" " * indent + "  ".join(cur))
    return lines


def report(term: Term, groups: list[Group], elapsed: float, args, nfiles: int) -> int:
    W = 20
    by_proj: dict[str, list[Group]] = {}
    for g in groups:
        by_proj.setdefault(g.project.split("/")[0], []).append(g)
    print("\n" + term.rule("Results"))
    for proj in sorted(by_proj):
        gs = by_proj[proj]
        n = len(gs)
        npass = sum(g.status == "PASS" for g in gs)
        nbad = sum(g.status in FAILING for g in gs)
        nwip = sum(g.status == "WIP" for g in gs)
        ntodo = sum(g.status == "TODO" for g in gs)
        g_, r_, y_ = (round(W * k / n) for k in (npass, nbad, nwip))
        g_ = min(g_, W); r_ = min(r_, W - g_); y_ = min(y_, W - g_ - r_)
        bar = "".join(term.c(c, ch * k) for c, ch, k in (
            ("32", term.bars[0], g_), ("31", term.bars[0], r_), ("33", term.bars[0], y_),
            ("90", term.bars[3], W - g_ - r_ - y_)) if k)
        col = "32;1" if npass == n else ("31;1" if nbad else "0")
        name = PROJECT_NAMES.get(proj, "")
        pc = "32;1" if npass == n else ("31;1" if nbad else ("33" if nwip else "90"))
        print(f" {term.c(pc, proj)}  {term.c('1', f'{name:<17}')} {bar}  {term.c(col, f'{npass}/{n}'.ljust(5))}"
              + term.dim(f" {nbad} failing" if nbad else (f" {nwip} wip" if nwip else "")))
        if ntodo and (args.verbose or ntodo < n):
            todo = [g.label for g in gs if g.status == "TODO"]
            for ln in wrap(term, [(term.dim(x), len(x)) for x in todo], 6):
                print(ln)
        if ntodo and not args.verbose and ntodo == n:
            print("      " + term.dim(f"nothing here yet ({ntodo} chips todo)"))
    notes = [f"{g.label}: {n}" for g in groups for p in g.plans for n in p.notes
             if "by position" in n]
    if notes:
        print("\n" + term.rule("Notes"))
        for n in dict.fromkeys(notes):
            print("  " + term.c("33", n))
    plans = [p for g in groups for p in g.plans]
    cnt = {s: sum(g.status == s for g in groups) for s in ("PASS", "WIP", "TODO")}
    nfail = sum(g.status in FAILING for g in groups)
    ran = sum(p.status in ("PASS",) or p.status in FAILING for p in plans)
    nmodel = sum(p.test.is_model and (p.status == "PASS" or p.status in FAILING) for p in plans)
    nsv = sum(p.test.sv and (p.status == "PASS" or p.status in FAILING) for p in plans)
    ncached = sum(g.plans[0].cached for g in groups if g.plans and all(q.cached for q in g.plans))
    print("\n" + term.rule())
    parts = []
    if nfail:
        parts.append(term.c("31;1", f"{nfail} failed"))
    parts.append(term.c("32;1", f"{cnt['PASS']} passed"))
    if cnt["WIP"]:
        parts.append(term.c("33", f"{cnt['WIP']} wip"))
    if cnt["TODO"]:
        parts.append(term.dim(f"{cnt['TODO']} todo"))
    head = term.badge("FAIL" if nfail else "PASS")
    print(f" {head} " + term.dim(f" {term.dot} ").join(parts)
          + term.dim(f"    {ran - nmodel - nsv} official + {nmodel} model"
                       + (f" + {nsv} sv" if nsv else "") + f" checks {term.dot} {elapsed:.1f}s"
                       + (f" {term.dot} {ncached} cached" if ncached else "")))
    if nfail:
        print(term.dim("   re-run only failures: python run_tests.py -f"))
    if cnt["PASS"] + nfail + cnt["WIP"] == 0:
        print(term.dim(f"   nothing implemented yet ({nfiles} RTL file(s) scanned). Scaffold one: "
                       f"python run_tests.py --new And   |   see names: --list"))
    bad = nfail + (cnt["WIP"] + cnt["TODO"] if args.strict else 0)
    return 1 if bad else 0


def write_junit(path: Path, plans: list[Plan]) -> None:
    ts = ET.Element("testsuite", name="nand2tetris", tests=str(len(plans)),
                    failures=str(sum(p.status in FAILING for p in plans)),
                    skipped=str(sum(p.status in ("TODO", "WIP") for p in plans)))
    for p in plans:
        tc = ET.SubElement(ts, "testcase", classname=p.test.project,
                           name=f"{p.test.top}[{p.test.kind}]", time=f"{p.secs:.3f}")
        if p.status in FAILING:
            ET.SubElement(tc, "failure", message=p.status).text = p.detail
        elif p.status in ("TODO", "WIP"):
            ET.SubElement(tc, "skipped", message=p.detail)
    ET.ElementTree(ts).write(path, encoding="utf-8", xml_declaration=True)


# --------------------------------------------------------------------------- #
# Scaffolding: `--new Mux4Way16` writes a ready-to-fill module with the right ports
# --------------------------------------------------------------------------- #
def snake(chip: str) -> str:
    s = re.sub(r"(?<=[a-z0-9])(?=[A-Z][a-z])", "_", chip).lower()
    return s + "_n2t" if s in RESERVED else s


def scaffold(chip: str, tests: list[TestFile], outdir: Path | None) -> int:
    chips = {t.top: t for t in tests}
    key = next((k for k in chips if norm(k) == norm(chip)), None)
    if key is None:
        print(f"unknown chip '{chip}'. Known: {', '.join(sorted(chips))}")
        return 2
    ref = HERE / "tests" / "_dev" / "chips.v"
    ports: list[tuple[str, str, int | None]] = []
    if ref.exists():
        for m in scan_text(ref.read_text(), ref):
            if m.name == key:
                ports = [(p.name, p.direction, p.width) for p in m.ports]
    if not ports and pins_of(key):
        i, o, clk = pins_of(key)
        ports = ([("clk", "input", 1)] if clk else []) + [(n, "input", w) for n, w in i] + \
                [(n, "output", w) for n, w in o]
    if not ports:
        print(f"no port list known for {key}")
        return 2
    mod = snake(key)
    top = chips[key].top_project
    if outdir is None:
        n = int(top) if top.isdigit() else 0
        outdir = next((d for d in sorted(HERE.iterdir())
                       if d.is_dir() and re.match(rf"0*{n}[_-]", d.name)), HERE)
    path = outdir / f"{mod}.sv"
    if path.exists():
        print(f"{rel(path)} already exists - not overwriting")
        return 1
    wid = max(len(f"[{w - 1}:0]") if w and w > 1 else 0 for _, _, w in ports)
    body = ",\n".join(f"    {d:<6} logic {(f'[{w - 1}:0]' if w and w > 1 else ''):<{wid}} {n}"
                      for n, d, w in ports)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"// {key} ({PROJECT_NAMES.get(top, 'project ' + top)})\n"
                    f"module {mod} (\n{body}\n);\n    // TODO: implement {key}\nendmodule\n")
    print(f"created {rel(path)}  (module {mod}; shows as WIP until it has logic)")
    return 0


# --------------------------------------------------------------------------- #
# Doctor / CLI
# --------------------------------------------------------------------------- #
def doctor(args, cfg_warn: str | None) -> int:
    ok = True
    print(f"python   {sys.version.split()[0]}")
    try:
        import cocotb as _c
        v = _c.__version__
        good = int(v.split(".")[0]) >= 2
        print(f"cocotb   {v}" + ("" if good else "   <-- need >= 2.0:  pip install -U cocotb"))
        ok &= good
    except Exception:                                     # noqa: BLE001
        print("cocotb   NOT INSTALLED   ->  pip install \"cocotb>=2\"")
        ok = False
    for s, exes in {"icarus": ["iverilog", "vvp"]}.items():
        found = [shutil.which(e) for e in exes]
        print(f"{s:<8} {'ok' if all(found) else 'missing'}"
              + ("   (optional)" if s != args.sim and not all(found) else ""))
        if s == args.sim:
            ok &= all(found)
    if args.sim == "icarus" and not shutil.which("iverilog"):
        print("         install: Linux/WSL `sudo apt install iverilog` | macOS `brew install "
              "icarus-verilog` | Windows: OSS CAD Suite or WSL")
    if cfg_warn:
        print("config  ", cfg_warn)
    if ok:                                                # end-to-end: build + simulate + cocotb
        d = args.build_dir / "_smoke"
        d.mkdir(parents=True, exist_ok=True)
        f = d / "smoke.sv"
        f.write_text("module n2t_smoke(input in, output out);\n  assign out = ~in;\nendmodule\n")
        t = TestFile(Path(__file__).resolve(), "model_Not", "Not", False, ["in"], ["out"],
                     {"in": 1, "out": 1}, True, "01")
        p = Plan(t, module=Module("n2t_smoke", f, 1), sources=[f], env={"N2T_MODEL": "Not"})
        args.waves, args.rows, args.timeout = False, 3, args.timeout or 120
        run_job(p, args, [d])
        print("smoke    " + ("ok  (compile + simulate + cocotb, %.1fs)" % p.secs if p.status == "PASS"
                             else f"FAILED ({p.status}): {p.detail}"))
        ok &= p.status == "PASS"
    return 0 if ok else 2


def parse_args():
    ap = argparse.ArgumentParser(
        prog="run_tests.py", formatter_class=argparse.RawDescriptionHelpFormatter,
        description="Zero-config cocotb runner for nand2tetris chips.",
        epilog="""examples:
  python run_tests.py                run everything it can find
  python run_tests.py and not alu    only these chips   (names ignore case, _ and _n2t)
  python run_tests.py p1             project 1 (p3 = memory, p5 = computer)
  python run_tests.py -w             watch: re-run what you change when you save
  python run_tests.py -f             re-run only what failed last time
  python run_tests.py --new Mux      create mux.sv with the right ports
  python run_tests.py --list         show chip -> module -> file, run nothing

Each chip gets (1) the official .tst/.cmp test and, for projects 1-3, (2) a golden-model
check: your chip vs a tiny Python reference, exhaustive where possible, else corner cases +
seeded random vectors (sequential chips: random op sequences, RAM address sweeps). It only
shows up in the output if it finds a problem the official test missed. --quick skips it.""")
    ap.add_argument("patterns", nargs="*", metavar="CHIP",
                    help="chip / module / file names, p1..p5 for a project, or a path fragment")
    ap.add_argument("--skip", nargs="*", default=[], metavar="CHIP")
    ap.add_argument("--rtl", nargs="*", type=Path, help="RTL files/folders (default: auto)")
    ap.add_argument("--tests", type=Path, default=HERE / "tests")
    ap.add_argument("--config", type=Path, default=HERE / "n2t.toml")
    ap.add_argument("--fresh", "--no-cache", dest="fresh", action="store_true",
                    help="re-run everything (by default chips whose files did not change and passed are skipped)")
    ap.add_argument("--sim", default=None, help="simulator (icarus)")
    ap.add_argument("-j", "--jobs", type=int, default=0, help="parallel tests (default: CPUs-1, max 8)")
    ap.add_argument("--timeout", type=float, default=None, help="seconds per test (default 300)")
    ap.add_argument("-x", "--fail-fast", action="store_true")
    ap.add_argument("-v", "--verbose", action="store_true", help="more rows, notes, TODO list")
    ap.add_argument("-w", "--watch", action="store_true", help="re-run when files change")
    ap.add_argument("-f", "--failed", action="store_true", help="only what failed last run")
    ap.add_argument("--quick", action="store_true", help="official tests only (skip model checks)")
    ap.add_argument("--models", action="store_true", help="model checks only")
    ap.add_argument("--sv", action="store_true",
                    help="also run your own SystemVerilog testbenches (tests/*.sv, *_tb.sv)")
    ap.add_argument("--strict", action="store_true", help="WIP/TODO count as failures")
    ap.add_argument("--list", action="store_true", help="show discovery/mapping and exit")
    ap.add_argument("--new", metavar="CHIP", help="create a skeleton module for CHIP and exit")
    ap.add_argument("-o", "--out", type=Path, help="folder for --new")
    ap.add_argument("--doctor", action="store_true", help="check environment and exit")
    ap.add_argument("--init", action="store_true", help="write a commented n2t.toml and exit")
    ap.add_argument("--clean", action="store_true", help="delete sim_build/ and exit")
    ap.add_argument("--waves", action="store_true")
    ap.add_argument("--no-color", action="store_true")
    ap.add_argument("--junit", type=Path, metavar="FILE")
    ap.add_argument("--json", type=Path, metavar="FILE", dest="json_out")
    ap.add_argument("--seed", type=int, help="seed for model checks (default 20240607)")
    ap.add_argument("--full", action="store_true", help="full RAM16K sweeps (slower)")
    ap.add_argument("--max-repeat", type=int, help="cap `repeat N` loops (HACK_MAX_REPEAT)")
    ap.add_argument("--build-dir", type=Path, default=HERE / "sim_build")
    ap.add_argument("--_job", help=argparse.SUPPRESS)
    return ap.parse_args()


def one_pass(args, term: Term, only_files: set[Path] | None = None) -> int:
    cfg, cfg_warn = load_config(args.config)
    if cfg_warn:
        print(term.c("33", "warning: " + cfg_warn))
    args.sim = args.sim or cfg.get("sim", os.environ.get("SIM", "icarus"))
    args.timeout = args.timeout or float(cfg.get("timeout", 300))
    args.rows = (60 if args.verbose else 8)

    roots = args.rtl or [HERE / r for r in cfg.get("rtl", [])] or [HERE]
    missing = [r for r in roots if not Path(r).exists()]
    if missing:
        print(term.c("31;1", "RTL path not found: ") + ", ".join(map(str, missing)))
        return 2
    files = find_rtl([Path(r) for r in roots], cfg.get("exclude", []))
    proj = scan_project(files)
    ASM_FILES[:] = find_files([Path(r) for r in roots], {".asm"}, cfg.get("exclude", []))

    if not args.tests.exists():
        print(term.c("31;1", f"tests folder not found: {args.tests}") +
              "\n  expected tests/ next to run_tests.py (or pass --tests PATH)")
        return 2
    tests, warns = discover_tests(args.tests)
    for w in warns:
        print(term.c("33", "warning: " + w))
    proj_tb = proj
    if args.sv:
        tbs = find_tb([Path(r) for r in roots], args.tests)
        proj_tb = scan_project(files + tbs)
        tests += discover_sv(tbs, proj_tb, tests)
    if not tests:
        print(term.c("31;1", f"no test_*.py files under {args.tests}"))
        return 2

    if args.new:
        return scaffold(args.new, tests, args.out)

    cache: dict = {}
    for t in tests:
        if t.top not in cache:
            cache[t.top] = resolve_module(t.top, proj, cfg.get("modules", {}))
    chosen = select(tests, args.patterns, args.skip, args.quick, args.models, cache)
    if args.failed:
        try:
            prev = set(json.loads((args.build_dir / "last_run.json").read_text()).get("failed", []))
        except Exception:                                 # noqa: BLE001
            prev = set()
        chosen = [t for t in chosen if t.stem in prev]
        if not prev:
            print("nothing failed last time (or no previous run) - running nothing")
            return 0
    if not chosen:
        print(term.c("33", "no tests match: ") + " ".join(args.patterns))
        print("known chips: " + ", ".join(sorted({t.top for t in tests})))
        return 2

    plans = [make_plan(t, proj, cfg, cache) for t in chosen]
    for p in plans:                                       # your own SV testbenches
        if p.test.sv and p.status == "RUN":
            p.sources, _ = closure(proj_tb, p.test.sv_top)
            p.sv_top = p.test.sv_top
            if p.module is None or not p.sources:
                p.status, p.detail = "TODO", "testbench has no module to test yet"
    if only_files is not None:                            # watch mode: only what changed
        plans = [p for p in plans if p.test.path in only_files or not p.sources or
                 any(s in only_files for s in p.sources)]
    groups = make_groups(plans)

    if args.list:
        print(term.rule(f"{len(files)} RTL file(s), {sum(len(v) for v in proj.modules.values())} module(s)"))
        for g in groups:
            st = g.status if g.status != "RUN" else "ready"
            print(chip_row(term, g, "READY" if st == "ready" else None))
            for p in g.plans[:1]:
                for n in p.notes:
                    print("      " + term.dim(n))
            if g.status in FAILING:
                print("      " + term.c("33", g.plans[0].detail.replace("\n", "\n      ")))
        return 0

    to_run = [p for p in plans if p.status == "RUN"]
    if to_run and args.sim == "icarus" and not shutil.which("iverilog"):
        print(term.c("31;1", "Icarus Verilog (iverilog) not found on PATH.") +
              "\n  Linux/WSL: sudo apt install iverilog   macOS: brew install icarus-verilog"
              "\n  Windows: OSS CAD Suite (adds iverilog/vvp) or WSL.   Check: python run_tests.py --doctor")
        return 2
    if to_run and cocotb is None:
        print(term.c("31;1", "cocotb is not installed in this Python.") + '  ->  pip install "cocotb>=2"')
        return 2

    if args.seed is not None:
        os.environ["N2T_SEED"] = str(args.seed)
    if args.full:
        os.environ["N2T_FULL"] = "1"
    if args.max_repeat:
        os.environ["HACK_MAX_REPEAT"] = str(args.max_repeat)

    t0 = time.time()
    print(term.rule(f"n2t {term.dot} cocotb {cocotb.__version__ if cocotb else '?'} {term.dot} {args.sim}"))
    print(term.dim(f" {len(files)} RTL file(s) {term.dot} {len(groups)} chips {term.dot} "
                   f"{len(to_run)} test runs {term.dot} {min(args.jobs, len(to_run)) or 1} parallel\n"))

    live = Live(term, sys.stdout.isatty() and not args.verbose)
    printed: set[int] = set()

    def maybe_print(g: Group) -> bool:
        if id(g) in printed or g.pending or (g.status == "TODO" and not args.verbose):
            return False
        printed.add(id(g))
        live.clear()
        if g.status in FAILING:
            print_failure(term, g, args.verbose)
        else:
            print(chip_row(term, g))
        return True

    ptr = 0

    def flush() -> bool:
        """Print finished chips in canonical order (a slow chip only delays the ones after it)."""
        nonlocal ptr
        shown = False
        while ptr < len(groups) and not groups[ptr].pending:
            shown |= maybe_print(groups[ptr])
            ptr += 1
        return shown

    stop = False
    flush()                                               # pre-flight verdicts
    ex = cf.ThreadPoolExecutor(max_workers=max(1, args.jobs))
    futs = {ex.submit(execute, p, args, proj_tb.incdirs): p
            for p in sorted(to_run, key=lambda q: not q.fast)}      # slowest first -> shorter wall time
    pending, done_n = set(futs), 0
    try:
        while pending:
            done, pending = cf.wait(pending, timeout=0.12, return_when=cf.FIRST_COMPLETED)
            for fu in done:
                done_n += 1
                fu.result()
                flush()
                if args.fail_fast and any(g.status in FAILING for g in groups[:ptr]):
                    stop = True
            if stop:
                print(term.c("33", "stopping at first failure (-x)"))
                break
            running = sorted(set(ACTIVE.values()))
            live.show(f"{done_n}/{len(to_run)}   {f' {term.dot} '.join(running[:6])}"
                      + (" ..." if len(running) > 6 else ""))
    except KeyboardInterrupt:
        stop = True
        live.clear()
        print(term.c("33", "interrupted"))
    finally:
        live.clear()
        ptr = len(groups) if not stop else ptr
        if not stop:
            for g in groups:
                maybe_print(g)
        for q in futs:
            q.cancel()
        for pr in list(RUNNING):
            kill_tree(pr)
        ex.shutdown(wait=True, cancel_futures=True)

    finished = [p for p in plans if p.status != "RUN"]
    for g in groups:
        g.plans = [p for p in g.plans if p.status != "RUN"]
    groups = [g for g in groups if g.plans]
    rc = report(term, groups, time.time() - t0, args, len(files))
    try:
        args.build_dir.mkdir(parents=True, exist_ok=True)
        (args.build_dir / "last_run.json").write_text(json.dumps(
            {"failed": [p.test.stem for p in finished if p.status in FAILING]}))
    except OSError:
        pass
    if args.junit:
        write_junit(args.junit, finished)
    if args.json_out:
        args.json_out.write_text(json.dumps([
            {"chip": p.test.top, "test": p.test.stem, "kind": p.test.kind, "status": p.status,
             "module": p.module.name if p.module else None, "detail": p.detail,
             "seconds": round(p.secs, 3)} for p in finished], indent=1))
    return 130 if stop and rc == 0 else rc


def watch_loop(args, term: Term) -> int:
    def snap() -> dict[Path, float]:
        cfg, _ = load_config(args.config)
        roots = args.rtl or [HERE / r for r in cfg.get("rtl", [])] or [HERE]
        fs = find_rtl([Path(r) for r in roots if Path(r).exists()], cfg.get("exclude", []))
        fs += list(args.tests.rglob("test_*.py")) + [args.config, Path(__file__).resolve()]
        out = {}
        for f in fs:
            try:
                out[f] = f.stat().st_mtime
            except OSError:
                pass
        return out

    before = snap()
    one_pass(args, term)
    print(term.dim(f"\n{time.strftime('%H:%M:%S')}  watching - save a .sv/.v/test file to re-run "
                   "only what changed, Ctrl+C to quit"))
    try:
        while True:
            time.sleep(0.5)
            now = snap()
            changed = {f for f in now if now[f] != before.get(f)} | (set(before) - set(now))
            if not changed:
                continue
            time.sleep(0.3)                               # let the editor finish writing
            before = snap()
            core = {f for f in changed if f == Path(__file__).resolve() or f == args.config}
            print("\033[2J\033[H" if term.color else "\n" + "-" * 60)
            names = sorted(rel(f) for f in changed)
            print(term.dim(f"{time.strftime('%H:%M:%S')}  changed: " + ", ".join(names[:4])
                           + (f" +{len(names) - 4} more" if len(names) > 4 else "")
                           + ("  (full re-run)" if core else "")))
            t0 = time.time()
            one_pass(args, term, None if core else changed)
            print(term.dim(f"\n{time.strftime('%H:%M:%S')}  done in {time.time() - t0:.1f}s - "
                           "watching for changes (save a file to re-run, Ctrl+C to quit)"))
    except KeyboardInterrupt:
        print()
        return 0


def main() -> int:
    args = parse_args()
    if args._job:
        return worker(args._job)
    if os.name == "nt" and (os.environ.get("WT_SESSION") or os.environ.get("TERM_PROGRAM")):
        for s in (sys.stdout, sys.stderr):                # modern Windows terminals / VS Code: real UTF-8
            try:
                s.reconfigure(encoding="utf-8", errors="replace")
            except Exception:                             # noqa: BLE001
                pass
    term = Term((sys.stdout.isatty() or "FORCE_COLOR" in os.environ) and not args.no_color
                and "NO_COLOR" not in os.environ)
    if args.clean:
        shutil.rmtree(args.build_dir, ignore_errors=True)
        print(f"removed {rel(args.build_dir)}")
        return 0
    if args.init:
        p = HERE / "n2t.toml"
        if p.exists():
            print(f"{p.name} already exists - not overwriting")
            return 1
        p.write_text(CONFIG_TEMPLATE)
        print(f"wrote {p}")
        return 0
    cfg, warn = load_config(args.config)
    args.sim = args.sim or cfg.get("sim", os.environ.get("SIM", "icarus"))
    if args.doctor:
        rc = doctor(args, warn)
        files = find_rtl([HERE / r for r in cfg.get("rtl", [])] or [HERE], cfg.get("exclude", []))
        proj = scan_project(files)
        tests, _ = discover_tests(args.tests) if args.tests.exists() else ([], [])
        print(f"rtl      {len(files)} file(s), {sum(len(v) for v in proj.modules.values())} module(s)")
        print(f"tests    {sum(not t.is_model for t in tests)} official + "
              f"{sum(t.is_model for t in tests)} model in {rel(args.tests)}")
        return rc
    if not args.jobs:
        n = os.cpu_count() or 2
        args.jobs = max(1, min(8, n - 1 if n >= 4 else n))      # leave one core free on bigger machines
    try:
        return watch_loop(args, term) if args.watch else one_pass(args, term)
    except KeyboardInterrupt:
        return 130


if __name__ == "__main__":
    sys.exit(main())
