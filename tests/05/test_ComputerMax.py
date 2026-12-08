"""cocotb test for `Computer`, generated from 05/ComputerMax.tst by tools/tst2cocotb.py."""

from pathlib import Path

import cocotb
from run_tests import Bench

TOP = "Computer"
CLOCKED = True

COLUMNS = [
    ("time", "S"),
    ("reset", "B"),
    ("ARegister[]", "D"),
    ("DRegister[]", "D"),
    ("PC[]", "D"),
    ("RAM16K[0]", "D"),
    ("RAM16K[1]", "D"),
    ("RAM16K[2]", "D"),
]
CHECKED = ['ARegister[]', 'DRegister[]', 'PC[]', 'RAM16K[0]', 'RAM16K[1]', 'RAM16K[2]']

EXPECTED = [
    {'ARegister[]': 0, 'DRegister[]': 0, 'PC[]': 0, 'RAM16K[0]': 3, 'RAM16K[1]': 5, 'RAM16K[2]': 0},
    {'ARegister[]': 0, 'DRegister[]': 0, 'PC[]': 1, 'RAM16K[0]': 3, 'RAM16K[1]': 5, 'RAM16K[2]': 0},
    {'ARegister[]': 0, 'DRegister[]': 3, 'PC[]': 2, 'RAM16K[0]': 3, 'RAM16K[1]': 5, 'RAM16K[2]': 0},
    {'ARegister[]': 1, 'DRegister[]': 3, 'PC[]': 3, 'RAM16K[0]': 3, 'RAM16K[1]': 5, 'RAM16K[2]': 0},
    {'ARegister[]': 1, 'DRegister[]': -2, 'PC[]': 4, 'RAM16K[0]': 3, 'RAM16K[1]': 5, 'RAM16K[2]': 0},
    {'ARegister[]': 10, 'DRegister[]': -2, 'PC[]': 5, 'RAM16K[0]': 3, 'RAM16K[1]': 5, 'RAM16K[2]': 0},
    {'ARegister[]': 10, 'DRegister[]': -2, 'PC[]': 6, 'RAM16K[0]': 3, 'RAM16K[1]': 5, 'RAM16K[2]': 0},
    {'ARegister[]': 1, 'DRegister[]': -2, 'PC[]': 7, 'RAM16K[0]': 3, 'RAM16K[1]': 5, 'RAM16K[2]': 0},
    {'ARegister[]': 1, 'DRegister[]': 5, 'PC[]': 8, 'RAM16K[0]': 3, 'RAM16K[1]': 5, 'RAM16K[2]': 0},
    {'ARegister[]': 12, 'DRegister[]': 5, 'PC[]': 9, 'RAM16K[0]': 3, 'RAM16K[1]': 5, 'RAM16K[2]': 0},
    {'ARegister[]': 12, 'DRegister[]': 5, 'PC[]': 12, 'RAM16K[0]': 3, 'RAM16K[1]': 5, 'RAM16K[2]': 0},
    {'ARegister[]': 2, 'DRegister[]': 5, 'PC[]': 13, 'RAM16K[0]': 3, 'RAM16K[1]': 5, 'RAM16K[2]': 0},
    {'ARegister[]': 2, 'DRegister[]': 5, 'PC[]': 14, 'RAM16K[0]': 3, 'RAM16K[1]': 5, 'RAM16K[2]': 5},
    {'ARegister[]': 14, 'DRegister[]': 5, 'PC[]': 15, 'RAM16K[0]': 3, 'RAM16K[1]': 5, 'RAM16K[2]': 5},
    {'ARegister[]': 14, 'DRegister[]': 5, 'PC[]': 14, 'RAM16K[0]': 3, 'RAM16K[1]': 5, 'RAM16K[2]': 5},
    {'ARegister[]': 14, 'DRegister[]': 5, 'PC[]': 0, 'RAM16K[0]': 3, 'RAM16K[1]': 5, 'RAM16K[2]': 5},
    {'ARegister[]': 14, 'DRegister[]': 5, 'PC[]': 0, 'RAM16K[0]': 23456, 'RAM16K[1]': 12345, 'RAM16K[2]': 5},
    {'ARegister[]': 0, 'DRegister[]': 5, 'PC[]': 1, 'RAM16K[0]': 23456, 'RAM16K[1]': 12345, 'RAM16K[2]': 5},
    {'ARegister[]': 0, 'DRegister[]': 23456, 'PC[]': 2, 'RAM16K[0]': 23456, 'RAM16K[1]': 12345, 'RAM16K[2]': 5},
    {'ARegister[]': 1, 'DRegister[]': 23456, 'PC[]': 3, 'RAM16K[0]': 23456, 'RAM16K[1]': 12345, 'RAM16K[2]': 5},
    {'ARegister[]': 1, 'DRegister[]': 11111, 'PC[]': 4, 'RAM16K[0]': 23456, 'RAM16K[1]': 12345, 'RAM16K[2]': 5},
    {'ARegister[]': 10, 'DRegister[]': 11111, 'PC[]': 5, 'RAM16K[0]': 23456, 'RAM16K[1]': 12345, 'RAM16K[2]': 5},
    {'ARegister[]': 10, 'DRegister[]': 11111, 'PC[]': 10, 'RAM16K[0]': 23456, 'RAM16K[1]': 12345, 'RAM16K[2]': 5},
    {'ARegister[]': 0, 'DRegister[]': 11111, 'PC[]': 11, 'RAM16K[0]': 23456, 'RAM16K[1]': 12345, 'RAM16K[2]': 5},
    {'ARegister[]': 0, 'DRegister[]': 23456, 'PC[]': 12, 'RAM16K[0]': 23456, 'RAM16K[1]': 12345, 'RAM16K[2]': 5},
    {'ARegister[]': 2, 'DRegister[]': 23456, 'PC[]': 13, 'RAM16K[0]': 23456, 'RAM16K[1]': 12345, 'RAM16K[2]': 5},
    {'ARegister[]': 2, 'DRegister[]': 23456, 'PC[]': 14, 'RAM16K[0]': 23456, 'RAM16K[1]': 12345, 'RAM16K[2]': 23456},
]


@cocotb.test()
async def test_ComputerMax(dut):
    t = Bench(dut, COLUMNS, CHECKED, EXPECTED, clocked=CLOCKED,
              program_dir=Path(__file__).parent)
    await t.start()
    await t.load_rom("Max.hack")
    await t.set("RAM16K[0]", 3)
    await t.set("RAM16K[1]", 5)
    await t.output()
    for _ in range(t.cap(14)):
        await t.tick()
        await t.tock()
        await t.output()
    await t.set("reset", 1)
    await t.tick()
    await t.tock()
    await t.output()
    await t.set("reset", 0)
    await t.set("RAM16K[0]", 23456)
    await t.set("RAM16K[1]", 12345)
    await t.output()
    for _ in range(t.cap(10)):
        await t.tick()
        await t.tock()
        await t.output()
    await t.finish()
