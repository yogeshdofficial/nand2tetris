"""cocotb test for `Add16`, generated from 02/Add16.tst by tools/tst2cocotb.py."""

from pathlib import Path

import cocotb
from run_tests import Bench

TOP = "Add16"
CLOCKED = False

COLUMNS = [
    ("a", "B"),
    ("b", "B"),
    ("out", "B"),
]
CHECKED = ['out']

EXPECTED = [
    {'out': 0},
    {'out': 65535},
    {'out': 65534},
    {'out': 65535},
    {'out': 19635},
    {'out': 43690},
]


@cocotb.test()
async def test_Add16(dut):
    t = Bench(dut, COLUMNS, CHECKED, EXPECTED, clocked=CLOCKED,
              program_dir=Path(__file__).parent)
    await t.start()
    await t.set("a", 0)
    await t.set("b", 0)
    await t.eval()
    await t.output()
    await t.set("a", 0)
    await t.set("b", 65535)
    await t.eval()
    await t.output()
    await t.set("a", 65535)
    await t.set("b", 65535)
    await t.eval()
    await t.output()
    await t.set("a", 43690)
    await t.set("b", 21845)
    await t.eval()
    await t.output()
    await t.set("a", 15555)
    await t.set("b", 4080)
    await t.eval()
    await t.output()
    await t.set("a", 4660)
    await t.set("b", 39030)
    await t.eval()
    await t.output()
    await t.finish()
