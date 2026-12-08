"""cocotb test for `Bit`, generated from 03/a/Bit.tst by tools/tst2cocotb.py."""

from pathlib import Path

import cocotb
from run_tests import Bench

TOP = "Bit"
CLOCKED = True

COLUMNS = [
    ("time", "S"),
    ("in", "B"),
    ("load", "B"),
    ("out", "B"),
]
CHECKED = ['out']

EXPECTED = [
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 0},
    {'out': 0},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
]


@cocotb.test()
async def test_Bit(dut):
    t = Bench(dut, COLUMNS, CHECKED, EXPECTED, clocked=CLOCKED,
              program_dir=Path(__file__).parent)
    await t.start()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 1)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 1)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 1)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 1)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 1)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.finish()
