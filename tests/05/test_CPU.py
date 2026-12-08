"""cocotb test for `CPU`, generated from 05/CPU.tst by tools/tst2cocotb.py."""

from pathlib import Path

import cocotb
from run_tests import Bench

TOP = "CPU"
CLOCKED = True

COLUMNS = [
    ("time", "S"),
    ("inM", "D"),
    ("instruction", "B"),
    ("reset", "B"),
    ("outM", "D"),
    ("writeM", "B"),
    ("addressM", "D"),
    ("pc", "D"),
    ("DRegister[]", "D"),
]
CHECKED = ['outM', 'writeM', 'addressM', 'pc', 'DRegister[]']

EXPECTED = [
    {'outM': None, 'writeM': 0, 'addressM': 0, 'pc': 0, 'DRegister[]': 0},
    {'outM': None, 'writeM': 0, 'addressM': 12345, 'pc': 1, 'DRegister[]': 0},
    {'outM': None, 'writeM': 0, 'addressM': 12345, 'pc': 1, 'DRegister[]': 12345},
    {'outM': None, 'writeM': 0, 'addressM': 12345, 'pc': 2, 'DRegister[]': 12345},
    {'outM': None, 'writeM': 0, 'addressM': 12345, 'pc': 2, 'DRegister[]': 12345},
    {'outM': None, 'writeM': 0, 'addressM': 23456, 'pc': 3, 'DRegister[]': 12345},
    {'outM': None, 'writeM': 0, 'addressM': 23456, 'pc': 3, 'DRegister[]': 11111},
    {'outM': None, 'writeM': 0, 'addressM': 11111, 'pc': 4, 'DRegister[]': 11111},
    {'outM': None, 'writeM': 0, 'addressM': 11111, 'pc': 4, 'DRegister[]': 11111},
    {'outM': None, 'writeM': 0, 'addressM': 1003, 'pc': 5, 'DRegister[]': 11111},
    {'outM': 11111, 'writeM': 1, 'addressM': 1003, 'pc': 5, 'DRegister[]': 11111},
    {'outM': 11111, 'writeM': 1, 'addressM': 1003, 'pc': 6, 'DRegister[]': 11111},
    {'outM': None, 'writeM': 0, 'addressM': 1003, 'pc': 6, 'DRegister[]': 11111},
    {'outM': None, 'writeM': 0, 'addressM': 1004, 'pc': 7, 'DRegister[]': 11111},
    {'outM': 11110, 'writeM': 1, 'addressM': 1004, 'pc': 7, 'DRegister[]': 11110},
    {'outM': 11109, 'writeM': 1, 'addressM': 1004, 'pc': 8, 'DRegister[]': 11110},
    {'outM': None, 'writeM': 0, 'addressM': 1004, 'pc': 8, 'DRegister[]': 11110},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 9, 'DRegister[]': 11110},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 9, 'DRegister[]': -1},
    {'outM': None, 'writeM': 0, 'addressM': 32767, 'pc': 10, 'DRegister[]': -1},
    {'outM': None, 'writeM': 0, 'addressM': 32767, 'pc': 10, 'DRegister[]': -1},
    {'outM': None, 'writeM': 0, 'addressM': 14, 'pc': 11, 'DRegister[]': -1},
    {'outM': None, 'writeM': 0, 'addressM': 14, 'pc': 11, 'DRegister[]': -1},
    {'outM': None, 'writeM': 0, 'addressM': 14, 'pc': 14, 'DRegister[]': -1},
    {'outM': None, 'writeM': 0, 'addressM': 14, 'pc': 14, 'DRegister[]': -1},
    {'outM': None, 'writeM': 0, 'addressM': 999, 'pc': 15, 'DRegister[]': -1},
    {'outM': None, 'writeM': 0, 'addressM': 999, 'pc': 15, 'DRegister[]': -1},
    {'outM': None, 'writeM': 0, 'addressM': 11112, 'pc': 16, 'DRegister[]': -1},
    {'outM': -1, 'writeM': 1, 'addressM': 11112, 'pc': 16, 'DRegister[]': -1},
    {'outM': -1, 'writeM': 1, 'addressM': 32767, 'pc': 17, 'DRegister[]': -1},
    {'outM': None, 'writeM': 0, 'addressM': 32767, 'pc': 17, 'DRegister[]': -1},
    {'outM': None, 'writeM': 0, 'addressM': 21, 'pc': 18, 'DRegister[]': -1},
    {'outM': None, 'writeM': 0, 'addressM': 21, 'pc': 18, 'DRegister[]': -1},
    {'outM': None, 'writeM': 0, 'addressM': 21, 'pc': 21, 'DRegister[]': -1},
    {'outM': None, 'writeM': 0, 'addressM': 21, 'pc': 21, 'DRegister[]': -1},
    {'outM': None, 'writeM': 0, 'addressM': 2, 'pc': 22, 'DRegister[]': -1},
    {'outM': 1, 'writeM': 1, 'addressM': 2, 'pc': 22, 'DRegister[]': 1},
    {'outM': 2, 'writeM': 1, 'addressM': 1, 'pc': 23, 'DRegister[]': 1},
    {'outM': 11112, 'writeM': 1, 'addressM': 1, 'pc': 23, 'DRegister[]': 1},
    {'outM': 11112, 'writeM': 1, 'addressM': 1, 'pc': 24, 'DRegister[]': 1},
    {'outM': 11110, 'writeM': 1, 'addressM': 1, 'pc': 24, 'DRegister[]': 1},
    {'outM': 11110, 'writeM': 1, 'addressM': 11110, 'pc': 25, 'DRegister[]': 1},
    {'outM': None, 'writeM': 0, 'addressM': 11110, 'pc': 25, 'DRegister[]': 1},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 26, 'DRegister[]': 1},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 26, 'DRegister[]': -1},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 27, 'DRegister[]': -1},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 27, 'DRegister[]': -1},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 28, 'DRegister[]': -1},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 28, 'DRegister[]': -1},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 29, 'DRegister[]': -1},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 29, 'DRegister[]': -1},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 30, 'DRegister[]': -1},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 30, 'DRegister[]': -1},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000, 'DRegister[]': -1},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000, 'DRegister[]': -1},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000, 'DRegister[]': -1},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000, 'DRegister[]': -1},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000, 'DRegister[]': -1},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000, 'DRegister[]': -1},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000, 'DRegister[]': -1},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000, 'DRegister[]': 0},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1001, 'DRegister[]': 0},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1001, 'DRegister[]': 0},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1002, 'DRegister[]': 0},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1002, 'DRegister[]': 0},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000, 'DRegister[]': 0},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000, 'DRegister[]': 0},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000, 'DRegister[]': 0},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000, 'DRegister[]': 0},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1001, 'DRegister[]': 0},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1001, 'DRegister[]': 0},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1002, 'DRegister[]': 0},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1002, 'DRegister[]': 0},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000, 'DRegister[]': 0},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000, 'DRegister[]': 0},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000, 'DRegister[]': 0},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000, 'DRegister[]': 1},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1001, 'DRegister[]': 1},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1001, 'DRegister[]': 1},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000, 'DRegister[]': 1},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000, 'DRegister[]': 1},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1001, 'DRegister[]': 1},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1001, 'DRegister[]': 1},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000, 'DRegister[]': 1},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000, 'DRegister[]': 1},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1001, 'DRegister[]': 1},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1001, 'DRegister[]': 1},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000, 'DRegister[]': 1},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000, 'DRegister[]': 1},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1001, 'DRegister[]': 1},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1001, 'DRegister[]': 1},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000, 'DRegister[]': 1},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000, 'DRegister[]': 1},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 0, 'DRegister[]': 1},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 0, 'DRegister[]': 1},
    {'outM': None, 'writeM': 0, 'addressM': 32767, 'pc': 1, 'DRegister[]': 1},
]


@cocotb.test()
async def test_CPU(dut):
    t = Bench(dut, COLUMNS, CHECKED, EXPECTED, clocked=CLOCKED,
              program_dir=Path(__file__).parent)
    await t.start()
    await t.set("instruction", 12345)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 60432)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 23456)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 57840)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 1003)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 58120)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 1004)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 58264)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 1000)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 62704)
    await t.set("inM", 11111)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 14)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 58116)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 999)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 64992)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 58152)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 21)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 59330)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 2)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 57528)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 64968)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 64680)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 1000)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 61072)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 58113)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 58114)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 58115)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 58116)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 58117)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 58118)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 58119)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 60048)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 58113)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 58114)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 58115)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 58116)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 58117)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 58118)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 58119)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 61392)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 58113)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 58114)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 58115)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 58116)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 58117)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 58118)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 58119)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("reset", 1)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 32767)
    await t.set("reset", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.finish()
