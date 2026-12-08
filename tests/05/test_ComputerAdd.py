"""cocotb test for `Computer`, generated from 05/ComputerAdd.tst by tools/tst2cocotb.py."""

from pathlib import Path

import cocotb
from run_tests import Bench

TOP = "Computer"
CLOCKED = True

COLUMNS = [
    ("time", "S"),
    ("reset", "B"),
    ("ARegister[0]", "D"),
    ("DRegister[0]", "D"),
    ("PC[]", "D"),
    ("RAM16K[0]", "D"),
    ("RAM16K[1]", "D"),
    ("RAM16K[2]", "D"),
]
CHECKED = ['ARegister[0]', 'DRegister[0]', 'PC[]', 'RAM16K[0]', 'RAM16K[1]', 'RAM16K[2]']

EXPECTED = [
    {'ARegister[0]': 0, 'DRegister[0]': 0, 'PC[]': 0, 'RAM16K[0]': 0, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[0]': 2, 'DRegister[0]': 0, 'PC[]': 1, 'RAM16K[0]': 0, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[0]': 2, 'DRegister[0]': 2, 'PC[]': 2, 'RAM16K[0]': 0, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[0]': 3, 'DRegister[0]': 2, 'PC[]': 3, 'RAM16K[0]': 0, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[0]': 3, 'DRegister[0]': 5, 'PC[]': 4, 'RAM16K[0]': 0, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[0]': 0, 'DRegister[0]': 5, 'PC[]': 5, 'RAM16K[0]': 0, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[0]': 0, 'DRegister[0]': 5, 'PC[]': 6, 'RAM16K[0]': 5, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[0]': 0, 'DRegister[0]': 5, 'PC[]': 0, 'RAM16K[0]': 0, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[0]': 2, 'DRegister[0]': 5, 'PC[]': 1, 'RAM16K[0]': 0, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[0]': 2, 'DRegister[0]': 2, 'PC[]': 2, 'RAM16K[0]': 0, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[0]': 3, 'DRegister[0]': 2, 'PC[]': 3, 'RAM16K[0]': 0, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[0]': 3, 'DRegister[0]': 5, 'PC[]': 4, 'RAM16K[0]': 0, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[0]': 0, 'DRegister[0]': 5, 'PC[]': 5, 'RAM16K[0]': 0, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[0]': 0, 'DRegister[0]': 5, 'PC[]': 6, 'RAM16K[0]': 5, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
]


@cocotb.test()
async def test_ComputerAdd(dut):
    t = Bench(dut, COLUMNS, CHECKED, EXPECTED, clocked=CLOCKED,
              program_dir=Path(__file__).parent)
    await t.start()
    await t.load_rom("Add.hack")
    await t.output()
    for _ in range(t.cap(6)):
        await t.tick()
        await t.tock()
        await t.output()
    await t.set("reset", 1)
    await t.set("RAM16K[0]", 0)
    await t.tick()
    await t.tock()
    await t.output()
    await t.set("reset", 0)
    for _ in range(t.cap(6)):
        await t.tick()
        await t.tock()
        await t.output()
    await t.finish()
