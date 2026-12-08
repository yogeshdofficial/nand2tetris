"""cocotb test for `FullAdder`, generated from 02/FullAdder.tst by tools/tst2cocotb.py."""

from pathlib import Path

import cocotb
from run_tests import Bench

TOP = "FullAdder"
CLOCKED = False

COLUMNS = [
    ("a", "B"),
    ("b", "B"),
    ("c", "B"),
    ("sum", "B"),
    ("carry", "B"),
]
CHECKED = ['sum', 'carry']

EXPECTED = [
    {'sum': 0, 'carry': 0},
    {'sum': 1, 'carry': 0},
    {'sum': 1, 'carry': 0},
    {'sum': 0, 'carry': 1},
    {'sum': 1, 'carry': 0},
    {'sum': 0, 'carry': 1},
    {'sum': 0, 'carry': 1},
    {'sum': 1, 'carry': 1},
]


@cocotb.test()
async def test_FullAdder(dut):
    t = Bench(dut, COLUMNS, CHECKED, EXPECTED, clocked=CLOCKED,
              program_dir=Path(__file__).parent)
    await t.start()
    await t.set("a", 0)
    await t.set("b", 0)
    await t.set("c", 0)
    await t.eval()
    await t.output()
    await t.set("c", 1)
    await t.eval()
    await t.output()
    await t.set("b", 1)
    await t.set("c", 0)
    await t.eval()
    await t.output()
    await t.set("c", 1)
    await t.eval()
    await t.output()
    await t.set("a", 1)
    await t.set("b", 0)
    await t.set("c", 0)
    await t.eval()
    await t.output()
    await t.set("c", 1)
    await t.eval()
    await t.output()
    await t.set("b", 1)
    await t.set("c", 0)
    await t.eval()
    await t.output()
    await t.set("c", 1)
    await t.eval()
    await t.output()
    await t.finish()
