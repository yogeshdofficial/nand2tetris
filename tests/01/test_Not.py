"""cocotb test for `Not`, generated from 01/Not.tst by tools/tst2cocotb.py."""

from pathlib import Path

import cocotb
from run_tests import Bench

TOP = "Not"
CLOCKED = False

COLUMNS = [
    ("in", "B"),
    ("out", "B"),
]
CHECKED = ['out']

EXPECTED = [
    {'out': 1},
    {'out': 0},
]


@cocotb.test()
async def test_Not(dut):
    t = Bench(dut, COLUMNS, CHECKED, EXPECTED, clocked=CLOCKED,
              program_dir=Path(__file__).parent)
    await t.start()
    await t.set("in", 0)
    await t.eval()
    await t.output()
    await t.set("in", 1)
    await t.eval()
    await t.output()
    await t.finish()
