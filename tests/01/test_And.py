"""cocotb test for `And`, generated from 01/And.tst by tools/tst2cocotb.py."""

from pathlib import Path

import cocotb
from run_tests import Bench

TOP = "And"
CLOCKED = False

COLUMNS = [
    ("a", "B"),
    ("b", "B"),
    ("out", "B"),
]
CHECKED = ['out']

EXPECTED = [
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 1},
]


@cocotb.test()
async def test_And(dut):
    t = Bench(dut, COLUMNS, CHECKED, EXPECTED, clocked=CLOCKED,
              program_dir=Path(__file__).parent)
    await t.start()
    await t.set("a", 0)
    await t.set("b", 0)
    await t.eval()
    await t.output()
    await t.set("a", 0)
    await t.set("b", 1)
    await t.eval()
    await t.output()
    await t.set("a", 1)
    await t.set("b", 0)
    await t.eval()
    await t.output()
    await t.set("a", 1)
    await t.set("b", 1)
    await t.eval()
    await t.output()
    await t.finish()
