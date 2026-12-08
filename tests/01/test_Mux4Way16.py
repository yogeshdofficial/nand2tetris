"""cocotb test for `Mux4Way16`, generated from 01/Mux4Way16.tst by tools/tst2cocotb.py."""

from pathlib import Path

import cocotb
from run_tests import Bench

TOP = "Mux4Way16"
CLOCKED = False

COLUMNS = [
    ("a", "B"),
    ("b", "B"),
    ("c", "B"),
    ("d", "B"),
    ("sel", "B"),
    ("out", "B"),
]
CHECKED = ['out']

EXPECTED = [
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 4660},
    {'out': 39030},
    {'out': 43690},
    {'out': 21845},
]


@cocotb.test()
async def test_Mux4Way16(dut):
    t = Bench(dut, COLUMNS, CHECKED, EXPECTED, clocked=CLOCKED,
              program_dir=Path(__file__).parent)
    await t.start()
    await t.set("a", 0)
    await t.set("b", 0)
    await t.set("c", 0)
    await t.set("d", 0)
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
    await t.set("a", 4660)
    await t.set("b", 39030)
    await t.set("c", 43690)
    await t.set("d", 21845)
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
