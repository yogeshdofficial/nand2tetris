"""cocotb test for `PC`, generated from 03/a/PC.tst by tools/tst2cocotb.py."""

from pathlib import Path

import cocotb
from run_tests import Bench

TOP = "PC"
CLOCKED = True

COLUMNS = [
    ("time", "S"),
    ("in", "D"),
    ("reset", "B"),
    ("load", "B"),
    ("inc", "B"),
    ("out", "D"),
]
CHECKED = ['out']

EXPECTED = [
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 1},
    {'out': 1},
    {'out': 2},
    {'out': 2},
    {'out': -32123},
    {'out': -32123},
    {'out': -32122},
    {'out': -32122},
    {'out': -32121},
    {'out': -32121},
    {'out': 12345},
    {'out': 12345},
    {'out': 0},
    {'out': 0},
    {'out': 12345},
    {'out': 12345},
    {'out': 0},
    {'out': 0},
    {'out': 1},
    {'out': 1},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 1},
    {'out': 1},
    {'out': 0},
]


@cocotb.test()
async def test_PC(dut):
    t = Bench(dut, COLUMNS, CHECKED, EXPECTED, clocked=CLOCKED,
              program_dir=Path(__file__).parent)
    await t.start()
    await t.set("in", 0)
    await t.set("reset", 0)
    await t.set("load", 0)
    await t.set("inc", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("inc", 1)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", -32123)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 1)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 12345)
    await t.set("load", 1)
    await t.set("inc", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("reset", 1)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("reset", 0)
    await t.set("inc", 1)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("reset", 1)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("reset", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("reset", 1)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("reset", 0)
    await t.set("load", 1)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("inc", 1)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 22222)
    await t.set("reset", 1)
    await t.set("inc", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.finish()
