"""cocotb test for `Computer`, generated from 05/ComputerAdd-external.tst by tools/tst2cocotb.py."""

from pathlib import Path

import cocotb
from run_tests import Bench

TOP = "Computer"
CLOCKED = True

COLUMNS = [
    ("time", "S"),
    ("reset", "B"),
    ("RAM16K[0]", "D"),
    ("RAM16K[1]", "D"),
    ("RAM16K[2]", "D"),
]
CHECKED = ['RAM16K[0]', 'RAM16K[1]', 'RAM16K[2]']

EXPECTED = [
    {'RAM16K[0]': 0, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'RAM16K[0]': 0, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'RAM16K[0]': 0, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'RAM16K[0]': 0, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'RAM16K[0]': 0, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'RAM16K[0]': 0, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'RAM16K[0]': 5, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'RAM16K[0]': 0, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'RAM16K[0]': 0, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'RAM16K[0]': 0, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'RAM16K[0]': 0, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'RAM16K[0]': 0, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'RAM16K[0]': 0, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
    {'RAM16K[0]': 5, 'RAM16K[1]': 0, 'RAM16K[2]': 0},
]


@cocotb.test()
async def test_ComputerAdd_external(dut):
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
