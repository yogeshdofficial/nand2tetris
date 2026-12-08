"""cocotb test for `Computer`, generated from 05/ComputerRect-external.tst by tools/tst2cocotb.py."""

from pathlib import Path

import cocotb
from run_tests import Bench

TOP = "Computer"
CLOCKED = True

COLUMNS = [
    ("time", "S"),
]
CHECKED = []

EXPECTED = [
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
    {},
]


@cocotb.test()
async def test_ComputerRect_external(dut):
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
