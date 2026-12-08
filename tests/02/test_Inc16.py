"""cocotb test for `Inc16`, generated from 02/Inc16.tst by tools/tst2cocotb.py."""

from pathlib import Path

import cocotb
from run_tests import Bench

TOP = "Inc16"
CLOCKED = False

COLUMNS = [
    ("in", "B"),
    ("out", "B"),
]
CHECKED = ['out']

EXPECTED = [
    {'out': 1},
    {'out': 0},
    {'out': 6},
    {'out': 65532},
]


@cocotb.test()
async def test_Inc16(dut):
    t = Bench(dut, COLUMNS, CHECKED, EXPECTED, clocked=CLOCKED,
              program_dir=Path(__file__).parent)
    await t.start()
    await t.set("in", 0)
    await t.eval()
    await t.output()
    await t.set("in", 65535)
    await t.eval()
    await t.output()
    await t.set("in", 5)
    await t.eval()
    await t.output()
    await t.set("in", 65531)
    await t.eval()
    await t.output()
    await t.finish()
