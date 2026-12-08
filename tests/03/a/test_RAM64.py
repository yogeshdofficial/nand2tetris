"""cocotb test for `RAM64`, generated from 03/a/RAM64.tst by tools/tst2cocotb.py."""

from pathlib import Path

import cocotb
from run_tests import Bench

TOP = "RAM64"
CLOCKED = True

COLUMNS = [
    ("time", "S"),
    ("in", "D"),
    ("load", "B"),
    ("address", "D"),
    ("out", "D"),
]
CHECKED = ['out']

EXPECTED = [
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 1313},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 4747},
    {'out': 4747},
    {'out': 4747},
    {'out': 1313},
    {'out': 1313},
    {'out': 1313},
    {'out': 0},
    {'out': 6363},
    {'out': 6363},
    {'out': 6363},
    {'out': 4747},
    {'out': 6363},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 4747},
    {'out': 0},
    {'out': 21845},
    {'out': 0},
    {'out': 21845},
    {'out': 0},
    {'out': 21845},
    {'out': 0},
    {'out': 21845},
    {'out': 0},
    {'out': 21845},
    {'out': 0},
    {'out': 21845},
    {'out': 0},
    {'out': 21845},
    {'out': 4747},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': -21846},
    {'out': -21846},
    {'out': -21846},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': -21846},
    {'out': 21845},
    {'out': 21845},
    {'out': -21846},
    {'out': 21845},
    {'out': 21845},
    {'out': -21846},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': -21846},
    {'out': 21845},
    {'out': 21845},
    {'out': -21846},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': -21846},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': -21846},
    {'out': 21845},
    {'out': 21845},
    {'out': -21846},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': -21846},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': -21846},
    {'out': 21845},
    {'out': 21845},
    {'out': -21846},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': -21846},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': -21846},
    {'out': 21845},
    {'out': 21845},
    {'out': -21846},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': -21846},
    {'out': 21845},
    {'out': 21845},
    {'out': -21846},
    {'out': 21845},
    {'out': 21845},
    {'out': -21846},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': -21846},
    {'out': 21845},
    {'out': -21846},
    {'out': 21845},
    {'out': 21845},
    {'out': -21846},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': -21846},
    {'out': -21846},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 0},
    {'out': 0},
    {'out': 1313},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 21845},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 21845},
    {'out': 1313},
    {'out': 21845},
    {'out': 0},
    {'out': 21845},
    {'out': 0},
    {'out': 21845},
    {'out': 0},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 0},
    {'out': 21845},
    {'out': 0},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': -21846},
    {'out': -21846},
    {'out': -21846},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': -21846},
    {'out': 21845},
    {'out': 21845},
    {'out': -21846},
    {'out': 21845},
    {'out': 21845},
    {'out': -21846},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': -21846},
    {'out': 21845},
    {'out': 21845},
    {'out': -21846},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': -21846},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': -21846},
    {'out': 21845},
    {'out': 21845},
    {'out': -21846},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': -21846},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': -21846},
    {'out': 21845},
    {'out': 21845},
    {'out': -21846},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': -21846},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': -21846},
    {'out': 21845},
    {'out': 21845},
    {'out': -21846},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': -21846},
    {'out': 21845},
    {'out': 21845},
    {'out': -21846},
    {'out': 21845},
    {'out': 21845},
    {'out': -21846},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': -21846},
    {'out': 21845},
    {'out': -21846},
    {'out': 21845},
    {'out': 21845},
    {'out': -21846},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': -21846},
    {'out': -21846},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
    {'out': 21845},
]


@cocotb.test()
async def test_RAM64(dut):
    t = Bench(dut, COLUMNS, CHECKED, EXPECTED, clocked=CLOCKED,
              program_dir=Path(__file__).parent)
    await t.start()
    await t.set("in", 0)
    await t.set("load", 0)
    await t.set("address", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 1)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 1313)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 13)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 4747)
    await t.set("address", 47)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 1)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 13)
    await t.eval()
    await t.output()
    await t.set("in", 6363)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 63)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 47)
    await t.eval()
    await t.output()
    await t.set("address", 63)
    await t.eval()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 40)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 41)
    await t.eval()
    await t.output()
    await t.set("address", 42)
    await t.eval()
    await t.output()
    await t.set("address", 43)
    await t.eval()
    await t.output()
    await t.set("address", 44)
    await t.eval()
    await t.output()
    await t.set("address", 45)
    await t.eval()
    await t.output()
    await t.set("address", 46)
    await t.eval()
    await t.output()
    await t.set("address", 47)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("in", 21845)
    await t.set("address", 40)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 41)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 42)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 43)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 44)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 45)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 46)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 47)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 40)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 41)
    await t.eval()
    await t.output()
    await t.set("address", 42)
    await t.eval()
    await t.output()
    await t.set("address", 43)
    await t.eval()
    await t.output()
    await t.set("address", 44)
    await t.eval()
    await t.output()
    await t.set("address", 45)
    await t.eval()
    await t.output()
    await t.set("address", 46)
    await t.eval()
    await t.output()
    await t.set("address", 47)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 40)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 40)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 41)
    await t.eval()
    await t.output()
    await t.set("address", 42)
    await t.eval()
    await t.output()
    await t.set("address", 43)
    await t.eval()
    await t.output()
    await t.set("address", 44)
    await t.eval()
    await t.output()
    await t.set("address", 45)
    await t.eval()
    await t.output()
    await t.set("address", 46)
    await t.eval()
    await t.output()
    await t.set("address", 47)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 40)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 41)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 40)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 41)
    await t.eval()
    await t.output()
    await t.set("address", 42)
    await t.eval()
    await t.output()
    await t.set("address", 43)
    await t.eval()
    await t.output()
    await t.set("address", 44)
    await t.eval()
    await t.output()
    await t.set("address", 45)
    await t.eval()
    await t.output()
    await t.set("address", 46)
    await t.eval()
    await t.output()
    await t.set("address", 47)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 41)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 42)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 40)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 41)
    await t.eval()
    await t.output()
    await t.set("address", 42)
    await t.eval()
    await t.output()
    await t.set("address", 43)
    await t.eval()
    await t.output()
    await t.set("address", 44)
    await t.eval()
    await t.output()
    await t.set("address", 45)
    await t.eval()
    await t.output()
    await t.set("address", 46)
    await t.eval()
    await t.output()
    await t.set("address", 47)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 42)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 43)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 40)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 41)
    await t.eval()
    await t.output()
    await t.set("address", 42)
    await t.eval()
    await t.output()
    await t.set("address", 43)
    await t.eval()
    await t.output()
    await t.set("address", 44)
    await t.eval()
    await t.output()
    await t.set("address", 45)
    await t.eval()
    await t.output()
    await t.set("address", 46)
    await t.eval()
    await t.output()
    await t.set("address", 47)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 43)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 44)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 40)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 41)
    await t.eval()
    await t.output()
    await t.set("address", 42)
    await t.eval()
    await t.output()
    await t.set("address", 43)
    await t.eval()
    await t.output()
    await t.set("address", 44)
    await t.eval()
    await t.output()
    await t.set("address", 45)
    await t.eval()
    await t.output()
    await t.set("address", 46)
    await t.eval()
    await t.output()
    await t.set("address", 47)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 44)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 45)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 40)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 41)
    await t.eval()
    await t.output()
    await t.set("address", 42)
    await t.eval()
    await t.output()
    await t.set("address", 43)
    await t.eval()
    await t.output()
    await t.set("address", 44)
    await t.eval()
    await t.output()
    await t.set("address", 45)
    await t.eval()
    await t.output()
    await t.set("address", 46)
    await t.eval()
    await t.output()
    await t.set("address", 47)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 45)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 46)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 40)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 41)
    await t.eval()
    await t.output()
    await t.set("address", 42)
    await t.eval()
    await t.output()
    await t.set("address", 43)
    await t.eval()
    await t.output()
    await t.set("address", 44)
    await t.eval()
    await t.output()
    await t.set("address", 45)
    await t.eval()
    await t.output()
    await t.set("address", 46)
    await t.eval()
    await t.output()
    await t.set("address", 47)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 46)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 47)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 40)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 41)
    await t.eval()
    await t.output()
    await t.set("address", 42)
    await t.eval()
    await t.output()
    await t.set("address", 43)
    await t.eval()
    await t.output()
    await t.set("address", 44)
    await t.eval()
    await t.output()
    await t.set("address", 45)
    await t.eval()
    await t.output()
    await t.set("address", 46)
    await t.eval()
    await t.output()
    await t.set("address", 47)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 47)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 40)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 41)
    await t.eval()
    await t.output()
    await t.set("address", 42)
    await t.eval()
    await t.output()
    await t.set("address", 43)
    await t.eval()
    await t.output()
    await t.set("address", 44)
    await t.eval()
    await t.output()
    await t.set("address", 45)
    await t.eval()
    await t.output()
    await t.set("address", 46)
    await t.eval()
    await t.output()
    await t.set("address", 47)
    await t.eval()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 5)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 13)
    await t.eval()
    await t.output()
    await t.set("address", 21)
    await t.eval()
    await t.output()
    await t.set("address", 29)
    await t.eval()
    await t.output()
    await t.set("address", 37)
    await t.eval()
    await t.output()
    await t.set("address", 45)
    await t.eval()
    await t.output()
    await t.set("address", 53)
    await t.eval()
    await t.output()
    await t.set("address", 61)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("in", 21845)
    await t.set("address", 5)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 13)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 21)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 29)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 37)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 45)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 53)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 61)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 5)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 13)
    await t.eval()
    await t.output()
    await t.set("address", 21)
    await t.eval()
    await t.output()
    await t.set("address", 29)
    await t.eval()
    await t.output()
    await t.set("address", 37)
    await t.eval()
    await t.output()
    await t.set("address", 45)
    await t.eval()
    await t.output()
    await t.set("address", 53)
    await t.eval()
    await t.output()
    await t.set("address", 61)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 5)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 5)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 13)
    await t.eval()
    await t.output()
    await t.set("address", 21)
    await t.eval()
    await t.output()
    await t.set("address", 29)
    await t.eval()
    await t.output()
    await t.set("address", 37)
    await t.eval()
    await t.output()
    await t.set("address", 45)
    await t.eval()
    await t.output()
    await t.set("address", 53)
    await t.eval()
    await t.output()
    await t.set("address", 61)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 5)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 13)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 5)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 13)
    await t.eval()
    await t.output()
    await t.set("address", 21)
    await t.eval()
    await t.output()
    await t.set("address", 29)
    await t.eval()
    await t.output()
    await t.set("address", 37)
    await t.eval()
    await t.output()
    await t.set("address", 45)
    await t.eval()
    await t.output()
    await t.set("address", 53)
    await t.eval()
    await t.output()
    await t.set("address", 61)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 13)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 21)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 5)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 13)
    await t.eval()
    await t.output()
    await t.set("address", 21)
    await t.eval()
    await t.output()
    await t.set("address", 29)
    await t.eval()
    await t.output()
    await t.set("address", 37)
    await t.eval()
    await t.output()
    await t.set("address", 45)
    await t.eval()
    await t.output()
    await t.set("address", 53)
    await t.eval()
    await t.output()
    await t.set("address", 61)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 21)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 29)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 5)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 13)
    await t.eval()
    await t.output()
    await t.set("address", 21)
    await t.eval()
    await t.output()
    await t.set("address", 29)
    await t.eval()
    await t.output()
    await t.set("address", 37)
    await t.eval()
    await t.output()
    await t.set("address", 45)
    await t.eval()
    await t.output()
    await t.set("address", 53)
    await t.eval()
    await t.output()
    await t.set("address", 61)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 29)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 37)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 5)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 13)
    await t.eval()
    await t.output()
    await t.set("address", 21)
    await t.eval()
    await t.output()
    await t.set("address", 29)
    await t.eval()
    await t.output()
    await t.set("address", 37)
    await t.eval()
    await t.output()
    await t.set("address", 45)
    await t.eval()
    await t.output()
    await t.set("address", 53)
    await t.eval()
    await t.output()
    await t.set("address", 61)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 37)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 45)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 5)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 13)
    await t.eval()
    await t.output()
    await t.set("address", 21)
    await t.eval()
    await t.output()
    await t.set("address", 29)
    await t.eval()
    await t.output()
    await t.set("address", 37)
    await t.eval()
    await t.output()
    await t.set("address", 45)
    await t.eval()
    await t.output()
    await t.set("address", 53)
    await t.eval()
    await t.output()
    await t.set("address", 61)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 45)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 53)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 5)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 13)
    await t.eval()
    await t.output()
    await t.set("address", 21)
    await t.eval()
    await t.output()
    await t.set("address", 29)
    await t.eval()
    await t.output()
    await t.set("address", 37)
    await t.eval()
    await t.output()
    await t.set("address", 45)
    await t.eval()
    await t.output()
    await t.set("address", 53)
    await t.eval()
    await t.output()
    await t.set("address", 61)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 53)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 61)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 5)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 13)
    await t.eval()
    await t.output()
    await t.set("address", 21)
    await t.eval()
    await t.output()
    await t.set("address", 29)
    await t.eval()
    await t.output()
    await t.set("address", 37)
    await t.eval()
    await t.output()
    await t.set("address", 45)
    await t.eval()
    await t.output()
    await t.set("address", 53)
    await t.eval()
    await t.output()
    await t.set("address", 61)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 61)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 5)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 13)
    await t.eval()
    await t.output()
    await t.set("address", 21)
    await t.eval()
    await t.output()
    await t.set("address", 29)
    await t.eval()
    await t.output()
    await t.set("address", 37)
    await t.eval()
    await t.output()
    await t.set("address", 45)
    await t.eval()
    await t.output()
    await t.set("address", 53)
    await t.eval()
    await t.output()
    await t.set("address", 61)
    await t.eval()
    await t.output()
    await t.finish()
