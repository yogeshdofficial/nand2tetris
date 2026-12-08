"""cocotb test for `Computer`, generated from 05/ComputerRect.tst by tools/tst2cocotb.py."""

from pathlib import Path

import cocotb
from run_tests import Bench

TOP = "Computer"
CLOCKED = True

COLUMNS = [
    ("time", "S"),
    ("ARegister[]", "D"),
    ("DRegister[]", "D"),
    ("PC[]", "D"),
    ("RAM16K[0]", "D"),
    ("RAM16K[1]", "D"),
    ("RAM16K[2]", "D"),
]
CHECKED = ['ARegister[]', 'DRegister[]', 'PC[]', 'RAM16K[0]', 'RAM16K[1]', 'RAM16K[2]']

EXPECTED = [
    {'ARegister[]': 0, 'DRegister[]': 0, 'PC[]': 0, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 0, 'DRegister[]': 0, 'PC[]': 1, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 0, 'DRegister[]': 4, 'PC[]': 2, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 23, 'DRegister[]': 4, 'PC[]': 3, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 23, 'DRegister[]': 4, 'PC[]': 4, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 16, 'DRegister[]': 4, 'PC[]': 5, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 16, 'DRegister[]': 4, 'PC[]': 6, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 16384, 'DRegister[]': 4, 'PC[]': 7, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 16384, 'DRegister[]': 16384, 'PC[]': 8, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 17, 'DRegister[]': 16384, 'PC[]': 9, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 17, 'DRegister[]': 16384, 'PC[]': 10, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 17, 'DRegister[]': 16384, 'PC[]': 11, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 16384, 'DRegister[]': 16384, 'PC[]': 12, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 16384, 'DRegister[]': 16384, 'PC[]': 13, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 17, 'DRegister[]': 16384, 'PC[]': 14, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 17, 'DRegister[]': 16384, 'PC[]': 15, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 32, 'DRegister[]': 16384, 'PC[]': 16, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 32, 'DRegister[]': 16416, 'PC[]': 17, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 17, 'DRegister[]': 16416, 'PC[]': 18, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 17, 'DRegister[]': 16416, 'PC[]': 19, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 16, 'DRegister[]': 16416, 'PC[]': 20, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 16, 'DRegister[]': 3, 'PC[]': 21, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 10, 'DRegister[]': 3, 'PC[]': 22, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 10, 'DRegister[]': 3, 'PC[]': 10, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 17, 'DRegister[]': 3, 'PC[]': 11, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 16416, 'DRegister[]': 3, 'PC[]': 12, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 16416, 'DRegister[]': 3, 'PC[]': 13, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 17, 'DRegister[]': 3, 'PC[]': 14, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 17, 'DRegister[]': 16416, 'PC[]': 15, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 32, 'DRegister[]': 16416, 'PC[]': 16, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 32, 'DRegister[]': 16448, 'PC[]': 17, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 17, 'DRegister[]': 16448, 'PC[]': 18, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 17, 'DRegister[]': 16448, 'PC[]': 19, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 16, 'DRegister[]': 16448, 'PC[]': 20, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 16, 'DRegister[]': 2, 'PC[]': 21, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 10, 'DRegister[]': 2, 'PC[]': 22, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 10, 'DRegister[]': 2, 'PC[]': 10, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 17, 'DRegister[]': 2, 'PC[]': 11, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 16448, 'DRegister[]': 2, 'PC[]': 12, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 16448, 'DRegister[]': 2, 'PC[]': 13, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 17, 'DRegister[]': 2, 'PC[]': 14, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 17, 'DRegister[]': 16448, 'PC[]': 15, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 32, 'DRegister[]': 16448, 'PC[]': 16, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 32, 'DRegister[]': 16480, 'PC[]': 17, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 17, 'DRegister[]': 16480, 'PC[]': 18, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 17, 'DRegister[]': 16480, 'PC[]': 19, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 16, 'DRegister[]': 16480, 'PC[]': 20, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 16, 'DRegister[]': 1, 'PC[]': 21, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 10, 'DRegister[]': 1, 'PC[]': 22, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 10, 'DRegister[]': 1, 'PC[]': 10, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 17, 'DRegister[]': 1, 'PC[]': 11, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 16480, 'DRegister[]': 1, 'PC[]': 12, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 16480, 'DRegister[]': 1, 'PC[]': 13, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 17, 'DRegister[]': 1, 'PC[]': 14, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 17, 'DRegister[]': 16480, 'PC[]': 15, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 32, 'DRegister[]': 16480, 'PC[]': 16, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 32, 'DRegister[]': 16512, 'PC[]': 17, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 17, 'DRegister[]': 16512, 'PC[]': 18, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 17, 'DRegister[]': 16512, 'PC[]': 19, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 16, 'DRegister[]': 16512, 'PC[]': 20, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 16, 'DRegister[]': 0, 'PC[]': 21, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 10, 'DRegister[]': 0, 'PC[]': 22, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 10, 'DRegister[]': 0, 'PC[]': 23, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'ARegister[]': 23, 'DRegister[]': 0, 'PC[]': 24, 'RAM16K[0]': 4, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
]


@cocotb.test()
async def test_ComputerRect(dut):
    t = Bench(dut, COLUMNS, CHECKED, EXPECTED, clocked=CLOCKED,
              program_dir=Path(__file__).parent)
    await t.start()
    await t.load_rom("Rect.hack")
    t.echo("Before you run this script, select the 'Screen' option from the 'View' menu")
    t.echo("A small rectangle should be drawn at the top left of the screen (the 'Screen' option of the 'View' menu should be selected.)")
    await t.set("RAM16K[0]", 4)
    await t.output()
    for _ in range(t.cap(63)):
        await t.tick()
        await t.tock()
        await t.output()
    await t.finish()
