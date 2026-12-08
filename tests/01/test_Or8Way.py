"""cocotb test for `Or8Way`, generated from 01/Or8Way.tst by tools/tst2cocotb.py."""

from pathlib import Path

import cocotb
from run_tests import Bench

TOP = "Or8Way"
CLOCKED = False

COLUMNS = [
    ("in", "B"),
    ("out", "B"),
]
CHECKED = ['out']

EXPECTED = [
    {'out': 0},
    {'out': 1},
    {'out': 1},
    {'out': 1},
    {'out': 1},
]


@cocotb.test()
async def test_Or8Way(dut):
    t = Bench(dut, COLUMNS, CHECKED, EXPECTED, clocked=CLOCKED,
              program_dir=Path(__file__).parent)
    await t.start()
    await t.set("in", 0)
    await t.eval()
    await t.output()
    await t.set("in", 255)
    await t.eval()
    await t.output()
    await t.set("in", 16)
    await t.eval()
    await t.output()
    await t.set("in", 1)
    await t.eval()
    await t.output()
    await t.set("in", 38)
    await t.eval()
    await t.output()
    await t.finish()
