"""cocotb test for `CPU`, generated from 05/CPU-external.tst by tools/tst2cocotb.py."""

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
]
CHECKED = ['outM', 'writeM', 'addressM', 'pc']

EXPECTED = [
    {'outM': None, 'writeM': 0, 'addressM': 0, 'pc': 0},
    {'outM': None, 'writeM': 0, 'addressM': 12345, 'pc': 1},
    {'outM': None, 'writeM': 0, 'addressM': 12345, 'pc': 1},
    {'outM': None, 'writeM': 0, 'addressM': 12345, 'pc': 2},
    {'outM': None, 'writeM': 0, 'addressM': 12345, 'pc': 2},
    {'outM': None, 'writeM': 0, 'addressM': 23456, 'pc': 3},
    {'outM': None, 'writeM': 0, 'addressM': 23456, 'pc': 3},
    {'outM': None, 'writeM': 0, 'addressM': 23456, 'pc': 4},
    {'outM': None, 'writeM': 0, 'addressM': 23456, 'pc': 4},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 5},
    {'outM': 11111, 'writeM': 1, 'addressM': 1000, 'pc': 5},
    {'outM': 11111, 'writeM': 1, 'addressM': 1000, 'pc': 6},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 6},
    {'outM': None, 'writeM': 0, 'addressM': 1001, 'pc': 7},
    {'outM': 11110, 'writeM': 1, 'addressM': 1001, 'pc': 7},
    {'outM': 11109, 'writeM': 1, 'addressM': 1001, 'pc': 8},
    {'outM': None, 'writeM': 0, 'addressM': 1001, 'pc': 8},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 9},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 9},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 10},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 10},
    {'outM': None, 'writeM': 0, 'addressM': 14, 'pc': 11},
    {'outM': None, 'writeM': 0, 'addressM': 14, 'pc': 11},
    {'outM': None, 'writeM': 0, 'addressM': 14, 'pc': 14},
    {'outM': None, 'writeM': 0, 'addressM': 14, 'pc': 14},
    {'outM': None, 'writeM': 0, 'addressM': 999, 'pc': 15},
    {'outM': None, 'writeM': 0, 'addressM': 999, 'pc': 15},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 16},
    {'outM': -1, 'writeM': 1, 'addressM': 1000, 'pc': 16},
    {'outM': -1, 'writeM': 1, 'addressM': 1000, 'pc': 17},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 17},
    {'outM': None, 'writeM': 0, 'addressM': 21, 'pc': 18},
    {'outM': None, 'writeM': 0, 'addressM': 21, 'pc': 18},
    {'outM': None, 'writeM': 0, 'addressM': 21, 'pc': 21},
    {'outM': None, 'writeM': 0, 'addressM': 21, 'pc': 21},
    {'outM': None, 'writeM': 0, 'addressM': 2, 'pc': 22},
    {'outM': None, 'writeM': 0, 'addressM': 2, 'pc': 22},
    {'outM': None, 'writeM': 0, 'addressM': 2, 'pc': 23},
    {'outM': None, 'writeM': 0, 'addressM': 2, 'pc': 23},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 24},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 24},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 25},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 25},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 26},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 26},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 27},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 27},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 28},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 28},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1001},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1001},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1002},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1002},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1001},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1001},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1002},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1002},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1001},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1001},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1001},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1001},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1001},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1001},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1001},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1001},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 1000},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 0},
    {'outM': None, 'writeM': 0, 'addressM': 1000, 'pc': 0},
    {'outM': None, 'writeM': 0, 'addressM': 32767, 'pc': 1},
]


@cocotb.test()
async def test_CPU_external(dut):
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
    await t.set("instruction", 57808)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 1000)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 58120)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 1001)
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
    await t.set("instruction", 62672)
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
    await t.set("instruction", 60896)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("instruction", 58120)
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
    await t.set("instruction", 57488)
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
