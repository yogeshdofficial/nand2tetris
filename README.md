# nand2tetris + cocotb

A zero-config test runner for **nand2tetris hardware projects 1-5 written in Verilog / SystemVerilog**.
Works for anyone: it finds your chips by name (any file layout, snake_case or CamelCase, `_n2t` suffix for
reserved words), runs the official `.tst/.cmp` tests converted to cocotb, adds exhaustive checks against
Python reference models, and tells you exactly what is wrong (pins, widths, X outputs, got vs want).
Works on Windows, macOS and Linux (`python run_tests.py`). Nothing to configure; `--init` writes an optional `n2t.toml`.

Files: `run_tests.py` (everything: runner, discovery, test runtime) and `tests/` (the 40 official
`.tst/.cmp` tests, projects 01-05). Drop both next to your `1_logic_gates/` etc.

    pip install "cocotb>=2"            # + a simulator: sudo apt install iverilog | brew install icarus-verilog
    python run_tests.py --doctor       # checks the setup, incl. a real compile+simulate smoke test
    python run_tests.py                # run everything it can find

| command | does |
|---|---|
| `python run_tests.py and not alu` | only those chips (case, `_`, `_n2t` ignored) |
| `python run_tests.py 01` | project 1 (`1`, `p1` also work; `03` memory, `05` computer) |
| `-w` / `-f` / `-x` | watch & re-run on save / only last failures / stop at first failure |
| `--new Mux4Way16` | create `mux4_way16.sv` in the project folder with the right ports |
| `--list` | which of your modules matches which chip, run nothing |
| `-v` | more rows, notes, TODO list |
| `--quick` | skip model checks |
| `--sv` | also run your own SystemVerilog testbenches (`tests/test_*.sv`, `*_tb.sv`); a testbench fails if it prints error/assert/fail lines or exits non-zero |

## Output
One aligned row per chip, in course order (Not, And, Or ...) (status badge, module, file, time), then per-project bars. Failures print immediately with the failing rows (inputs, got, want);
everything else is in the final project bars. Statuses: PASS, FAIL, BUILD-FAIL, PIN-ERROR, TIMEOUT,
WIP (empty module or `// n2t: wip` in the file), TODO (no module yet). WIP/TODO never fail the run
(`--strict` makes them). Exit code 0 = no failures; `--junit f.xml`, `--json f.json` for CI.

## Model checks (projects 1-3, automatic, extra)
The official tests try a handful of vectors. For each chip in projects 1-3 the runner also compares your
chip with a tiny Python reference: every input combination when that is feasible (all 1-bit gates, Not16,
Inc16, Or8Way, adders...), otherwise corner cases + seeded random vectors (ALU: all 64 control combos);
for Bit/Register/PC/RAM: random op sequences checked before the edge, after the rising and falling edge,
plus full write/read sweeps of every RAM address. It is silent when you pass, and prints only if it finds a
bug the official test missed (or, when both fail, one dim line). `--quick` skips it, `--seed N` replays.

## How matching works
- RTL: every `.sv/.v` under the folder (skips `.venv`, `tests/`, `test_*`, `tb_*`, `sim_build`); only the files
  a module needs are compiled, so one broken file never hides the rest.
- Module: `And` -> `and_n2t`, `Mux4Way16` -> `mux_4way_16`, `HalfAdder` -> `half_adder`, `ALU` -> `alu`.
- Pins: exact, case/underscore-insensitive, common aliases, then by position (listed under Notes). Wrong width or
  a missing pin -> PIN-ERROR with the fix. Extra input ports (e.g. `rst`) are held at 0.
- Your `Mult.asm` / `Fill.asm` are found anywhere in the project.
- Overrides (optional, `python run_tests.py --init` writes a commented `n2t.toml`): `[modules]`, `[pins]`, `[probes]`.

## Good to know
- `module and / or / not / xor / bit ...` are reserved Verilog words -> name them `and_n2t`, `bit_n2t`... (reported).
- Sequential chips need a rising-edge `clk` port; the official tests expect state to start at 0 (`initial q = 0;`).
- RAM/CPU/Computer tests peek at internals; defaults `cpu.a_reg`, `cpu.d_reg`, `cpu.pc_reg`,
  `memory.ram16k.mem[i]`, `memory.screen.mem[i]`, `rom.mem[i]` -> change under `[probes]`.
- A hung simulation (combinational loop) is killed after 300 s (`--timeout`). FillAutomatic takes ~13 s;
  `--max-repeat 2000` caps long loops for quick iterations (that test will then fail by design).
- `tests/_dev/` (optional): `chips.v` reference chips used by `--new` and to self-test the suite
  (`HACK_RAM_KBD=kbd python run_tests.py --rtl tests/_dev`), `tst2cocotb.py` converts more `.tst` files.
- Colors: automatic; `--no-color` / `NO_COLOR=1` off, `FORCE_COLOR=1` on.

## Speed, watch & errors
- Long clocked tests (Fill, Mult) use a self-clocking wrapper: ~5x faster (Fill ≈13 s, whole suite ≈35 s).
- `-w` watch mode: re-runs only what changed, timestamps, clears screen.
- Errors are wrapped, never cut off (8 rows by default, `-v` for 60); log path always shown.

- Result cache: a chip that passed and whose files (RTL it uses, test, `.asm`, settings, `run_tests.py`) did not change
  is skipped and shown as `cached` (second run of the whole suite ≈ 0.1 s). `--fresh` forces a full re-run; failures are never cached.
- Parallelism: `-j N` (default CPUs-1, max 8; 1 per core on small machines).
