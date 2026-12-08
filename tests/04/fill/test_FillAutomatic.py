"""cocotb test for `Computer`, generated from 04/fill/FillAutomatic.tst by tools/tst2cocotb.py."""

from pathlib import Path

import cocotb
from run_tests import Bench

TOP = "Computer"
CLOCKED = True

COLUMNS = [
    ("RAM[16384]", "D"),
    ("RAM[17648]", "D"),
    ("RAM[18349]", "D"),
    ("RAM[19444]", "D"),
    ("RAM[20771]", "D"),
    ("RAM[21031]", "D"),
    ("RAM[22596]", "D"),
    ("RAM[23754]", "D"),
    ("RAM[24575]", "D"),
]
CHECKED = ['RAM[16384]', 'RAM[17648]', 'RAM[18349]', 'RAM[19444]', 'RAM[20771]', 'RAM[21031]', 'RAM[22596]', 'RAM[23754]', 'RAM[24575]']

EXPECTED = [
    {'RAM[16384]': 0, 'RAM[17648]': 0, 'RAM[18349]': 0, 'RAM[19444]': 0, 'RAM[20771]': 0, 'RAM[21031]': 0, 'RAM[22596]': 0, 'RAM[23754]': 0, 'RAM[24575]': 0},
    {'RAM[16384]': -1, 'RAM[17648]': -1, 'RAM[18349]': -1, 'RAM[19444]': -1, 'RAM[20771]': -1, 'RAM[21031]': -1, 'RAM[22596]': -1, 'RAM[23754]': -1, 'RAM[24575]': -1},
    {'RAM[16384]': 0, 'RAM[17648]': 0, 'RAM[18349]': 0, 'RAM[19444]': 0, 'RAM[20771]': 0, 'RAM[21031]': 0, 'RAM[22596]': 0, 'RAM[23754]': 0, 'RAM[24575]': 0},
]


@cocotb.test()
async def test_FillAutomatic(dut):
    t = Bench(dut, COLUMNS, CHECKED, EXPECTED, clocked=CLOCKED,
              program_dir=Path(__file__).parent)
    await t.start()
    await t.load_rom("Fill.asm")
    await t.set("RAM[24576]", 0)
    await t.ticktock(1000000)
    await t.output()
    await t.set("RAM[24576]", 1)
    await t.ticktock(1000000)
    await t.output()
    await t.set("RAM[24576]", 0)
    await t.ticktock(1000000)
    await t.output()
    await t.finish()
