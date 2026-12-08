"""cocotb test for `DMux4Way`, generated from 01/DMux4Way.tst by tools/tst2cocotb.py."""

from pathlib import Path

import cocotb
from run_tests import Bench

TOP = "DMux4Way"
CLOCKED = False

COLUMNS = [
    ("in", "B"),
    ("sel", "B"),
    ("a", "B"),
    ("b", "B"),
    ("c", "B"),
    ("d", "B"),
]
CHECKED = ['a', 'b', 'c', 'd']

EXPECTED = [
    {'a': 0, 'b': 0, 'c': 0, 'd': 0},
    {'a': 0, 'b': 0, 'c': 0, 'd': 0},
    {'a': 0, 'b': 0, 'c': 0, 'd': 0},
    {'a': 0, 'b': 0, 'c': 0, 'd': 0},
    {'a': 1, 'b': 0, 'c': 0, 'd': 0},
    {'a': 0, 'b': 1, 'c': 0, 'd': 0},
    {'a': 0, 'b': 0, 'c': 1, 'd': 0},
    {'a': 0, 'b': 0, 'c': 0, 'd': 1},
]


@cocotb.test()
async def test_DMux4Way(dut):
    t = Bench(dut, COLUMNS, CHECKED, EXPECTED, clocked=CLOCKED,
              program_dir=Path(__file__).parent)
    await t.start()
    await t.set("in", 0)
    await t.set("sel", 0)
    await t.eval()
    await t.output()
    await t.set("sel", 1)
    await t.eval()
    await t.output()
    await t.set("sel", 2)
    await t.eval()
    await t.output()
    await t.set("sel", 3)
    await t.eval()
    await t.output()
    await t.set("in", 1)
    await t.set("sel", 0)
    await t.eval()
    await t.output()
    await t.set("sel", 1)
    await t.eval()
    await t.output()
    await t.set("sel", 2)
    await t.eval()
    await t.output()
    await t.set("sel", 3)
    await t.eval()
    await t.output()
    await t.finish()
