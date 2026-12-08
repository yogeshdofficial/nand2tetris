"""cocotb test for `Computer`, generated from 04/mult/Mult.tst by tools/tst2cocotb.py."""

from pathlib import Path

import cocotb
from run_tests import Bench

TOP = "Computer"
CLOCKED = True

COLUMNS = [
    ("RAM[0]", "D"),
    ("RAM[1]", "D"),
    ("RAM[2]", "D"),
]
CHECKED = ['RAM[0]', 'RAM[1]', 'RAM[2]']

EXPECTED = [
    {'RAM[0]': 0, 'RAM[1]': 0, 'RAM[2]': 0},
    {'RAM[0]': 1, 'RAM[1]': 0, 'RAM[2]': 0},
    {'RAM[0]': 0, 'RAM[1]': 2, 'RAM[2]': 0},
    {'RAM[0]': 3, 'RAM[1]': 1, 'RAM[2]': 3},
    {'RAM[0]': 2, 'RAM[1]': 4, 'RAM[2]': 8},
    {'RAM[0]': 6, 'RAM[1]': 7, 'RAM[2]': 42},
]


@cocotb.test()
async def test_Mult(dut):
    t = Bench(dut, COLUMNS, CHECKED, EXPECTED, clocked=CLOCKED,
              program_dir=Path(__file__).parent)
    await t.start()
    await t.load_rom("Mult.asm")
    await t.set("RAM[0]", 0)
    await t.set("RAM[1]", 0)
    await t.set("RAM[2]", -1)
    await t.ticktock(20)
    await t.set("RAM[0]", 0)
    await t.set("RAM[1]", 0)
    await t.output()
    await t.set("PC", 0)
    await t.set("RAM[0]", 1)
    await t.set("RAM[1]", 0)
    await t.set("RAM[2]", -1)
    await t.ticktock(50)
    await t.set("RAM[0]", 1)
    await t.set("RAM[1]", 0)
    await t.output()
    await t.set("PC", 0)
    await t.set("RAM[0]", 0)
    await t.set("RAM[1]", 2)
    await t.set("RAM[2]", -1)
    await t.ticktock(80)
    await t.set("RAM[0]", 0)
    await t.set("RAM[1]", 2)
    await t.output()
    await t.set("PC", 0)
    await t.set("RAM[0]", 3)
    await t.set("RAM[1]", 1)
    await t.set("RAM[2]", -1)
    await t.ticktock(120)
    await t.set("RAM[0]", 3)
    await t.set("RAM[1]", 1)
    await t.output()
    await t.set("PC", 0)
    await t.set("RAM[0]", 2)
    await t.set("RAM[1]", 4)
    await t.set("RAM[2]", -1)
    await t.ticktock(150)
    await t.set("RAM[0]", 2)
    await t.set("RAM[1]", 4)
    await t.output()
    await t.set("PC", 0)
    await t.set("RAM[0]", 6)
    await t.set("RAM[1]", 7)
    await t.set("RAM[2]", -1)
    await t.ticktock(210)
    await t.set("RAM[0]", 6)
    await t.set("RAM[1]", 7)
    await t.output()
    await t.finish()
