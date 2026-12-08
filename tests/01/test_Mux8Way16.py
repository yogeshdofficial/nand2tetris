"""cocotb test for `Mux8Way16`, generated from 01/Mux8Way16.tst by tools/tst2cocotb.py."""

from pathlib import Path

import cocotb
from run_tests import Bench

TOP = "Mux8Way16"
CLOCKED = False

COLUMNS = [
    ("a", "B"),
    ("b", "B"),
    ("c", "B"),
    ("d", "B"),
    ("e", "B"),
    ("f", "B"),
    ("g", "B"),
    ("h", "B"),
    ("sel", "B"),
    ("out", "B"),
]
CHECKED = ['out']

EXPECTED = [
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 4660},
    {'out': 9029},
    {'out': 13398},
    {'out': 17767},
    {'out': 22136},
    {'out': 26505},
    {'out': 30874},
    {'out': 35243},
]


@cocotb.test()
async def test_Mux8Way16(dut):
    t = Bench(dut, COLUMNS, CHECKED, EXPECTED, clocked=CLOCKED,
              program_dir=Path(__file__).parent)
    await t.start()
    await t.set("a", 0)
    await t.set("b", 0)
    await t.set("c", 0)
    await t.set("d", 0)
    await t.set("e", 0)
    await t.set("f", 0)
    await t.set("g", 0)
    await t.set("h", 0)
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
    await t.set("sel", 4)
    await t.eval()
    await t.output()
    await t.set("sel", 5)
    await t.eval()
    await t.output()
    await t.set("sel", 6)
    await t.eval()
    await t.output()
    await t.set("sel", 7)
    await t.eval()
    await t.output()
    await t.set("a", 4660)
    await t.set("b", 9029)
    await t.set("c", 13398)
    await t.set("d", 17767)
    await t.set("e", 22136)
    await t.set("f", 26505)
    await t.set("g", 30874)
    await t.set("h", 35243)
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
    await t.set("sel", 4)
    await t.eval()
    await t.output()
    await t.set("sel", 5)
    await t.eval()
    await t.output()
    await t.set("sel", 6)
    await t.eval()
    await t.output()
    await t.set("sel", 7)
    await t.eval()
    await t.output()
    await t.finish()
