"""cocotb test for `Computer`, generated from 05/ComputerMax-external.tst by tools/tst2cocotb.py."""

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
    {'RAM16K[0]': 3, 'RAM16K[1]': 5, 'RAM16K[2]': 0},
    {'RAM16K[0]': 3, 'RAM16K[1]': 5, 'RAM16K[2]': 0},
    {'RAM16K[0]': 3, 'RAM16K[1]': 5, 'RAM16K[2]': 0},
    {'RAM16K[0]': 3, 'RAM16K[1]': 5, 'RAM16K[2]': 0},
    {'RAM16K[0]': 3, 'RAM16K[1]': 5, 'RAM16K[2]': 0},
    {'RAM16K[0]': 3, 'RAM16K[1]': 5, 'RAM16K[2]': 0},
    {'RAM16K[0]': 3, 'RAM16K[1]': 5, 'RAM16K[2]': 0},
    {'RAM16K[0]': 3, 'RAM16K[1]': 5, 'RAM16K[2]': 0},
    {'RAM16K[0]': 3, 'RAM16K[1]': 5, 'RAM16K[2]': 0},
    {'RAM16K[0]': 3, 'RAM16K[1]': 5, 'RAM16K[2]': 0},
    {'RAM16K[0]': 3, 'RAM16K[1]': 5, 'RAM16K[2]': 0},
    {'RAM16K[0]': 3, 'RAM16K[1]': 5, 'RAM16K[2]': 0},
    {'RAM16K[0]': 3, 'RAM16K[1]': 5, 'RAM16K[2]': 5},
    {'RAM16K[0]': 3, 'RAM16K[1]': 5, 'RAM16K[2]': 5},
    {'RAM16K[0]': 3, 'RAM16K[1]': 5, 'RAM16K[2]': 5},
    {'RAM16K[0]': 3, 'RAM16K[1]': 5, 'RAM16K[2]': 5},
    {'RAM16K[0]': 23456, 'RAM16K[1]': 12345, 'RAM16K[2]': 5},
    {'RAM16K[0]': 23456, 'RAM16K[1]': 12345, 'RAM16K[2]': 5},
    {'RAM16K[0]': 23456, 'RAM16K[1]': 12345, 'RAM16K[2]': 5},
    {'RAM16K[0]': 23456, 'RAM16K[1]': 12345, 'RAM16K[2]': 5},
    {'RAM16K[0]': 23456, 'RAM16K[1]': 12345, 'RAM16K[2]': 5},
    {'RAM16K[0]': 23456, 'RAM16K[1]': 12345, 'RAM16K[2]': 5},
    {'RAM16K[0]': 23456, 'RAM16K[1]': 12345, 'RAM16K[2]': 5},
    {'RAM16K[0]': 23456, 'RAM16K[1]': 12345, 'RAM16K[2]': 5},
    {'RAM16K[0]': 23456, 'RAM16K[1]': 12345, 'RAM16K[2]': 5},
    {'RAM16K[0]': 23456, 'RAM16K[1]': 12345, 'RAM16K[2]': 5},
    {'RAM16K[0]': 23456, 'RAM16K[1]': 12345, 'RAM16K[2]': 23456},
]


@cocotb.test()
async def test_ComputerMax_external(dut):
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
