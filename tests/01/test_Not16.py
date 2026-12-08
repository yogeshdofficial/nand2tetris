"""cocotb test for `Not16`, generated from 01/Not16.tst by tools/tst2cocotb.py."""

from pathlib import Path

import cocotb
from run_tests import Bench

TOP = "Not16"
CLOCKED = False

COLUMNS = [
    ("in", "B"),
    ("out", "B"),
]
CHECKED = ['out']

EXPECTED = [
    {'out': 65535},
    {'out': 0},
    {'out': 21845},
    {'out': 49980},
    {'out': 60875},
]


@cocotb.test()
async def test_Not16(dut):
    t = Bench(dut, COLUMNS, CHECKED, EXPECTED, clocked=CLOCKED,
              program_dir=Path(__file__).parent)
    await t.start()
    await t.set("in", 0)
    await t.eval()
    await t.output()
    await t.set("in", 65535)
    await t.eval()
    await t.output()
    await t.set("in", 43690)
    await t.eval()
    await t.output()
    await t.set("in", 15555)
    await t.eval()
    await t.output()
    await t.set("in", 4660)
    await t.eval()
    await t.output()
    await t.finish()
