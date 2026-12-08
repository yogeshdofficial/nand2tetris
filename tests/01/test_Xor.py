"""cocotb test for `Xor`, generated from 01/Xor.tst by tools/tst2cocotb.py."""

from pathlib import Path

import cocotb
from run_tests import Bench

TOP = "Xor"
CLOCKED = False

COLUMNS = [
    ("a", "B"),
    ("b", "B"),
    ("out", "B"),
]
CHECKED = ['out']

EXPECTED = [
    {'out': 0},
    {'out': 1},
    {'out': 1},
    {'out': 0},
]


@cocotb.test()
async def test_Xor(dut):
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
