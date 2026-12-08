"""cocotb test for `RAM16K`, generated from 03/b/RAM16K.tst by tools/tst2cocotb.py."""

from pathlib import Path

import cocotb
from run_tests import Bench

TOP = "RAM16K"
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
    {'out': 4321},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 12345},
    {'out': 12345},
    {'out': 12345},
    {'out': 4321},
    {'out': 4321},
    {'out': 4321},
    {'out': 0},
    {'out': 16383},
    {'out': 16383},
    {'out': 16383},
    {'out': 12345},
    {'out': 16383},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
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
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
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
async def test_RAM16K(dut):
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
    await t.set("in", 4321)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 4321)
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
    await t.set("in", 12345)
    await t.set("address", 12345)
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
    await t.set("address", 4321)
    await t.eval()
    await t.output()
    await t.set("in", 16383)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 16383)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 12345)
    await t.eval()
    await t.output()
    await t.set("address", 16383)
    await t.eval()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 10920)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 10921)
    await t.eval()
    await t.output()
    await t.set("address", 10922)
    await t.eval()
    await t.output()
    await t.set("address", 10923)
    await t.eval()
    await t.output()
    await t.set("address", 10924)
    await t.eval()
    await t.output()
    await t.set("address", 10925)
    await t.eval()
    await t.output()
    await t.set("address", 10926)
    await t.eval()
    await t.output()
    await t.set("address", 10927)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("in", 21845)
    await t.set("address", 10920)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 10921)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 10922)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 10923)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 10924)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 10925)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 10926)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 10927)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 10920)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 10921)
    await t.eval()
    await t.output()
    await t.set("address", 10922)
    await t.eval()
    await t.output()
    await t.set("address", 10923)
    await t.eval()
    await t.output()
    await t.set("address", 10924)
    await t.eval()
    await t.output()
    await t.set("address", 10925)
    await t.eval()
    await t.output()
    await t.set("address", 10926)
    await t.eval()
    await t.output()
    await t.set("address", 10927)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 10920)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 10920)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 10921)
    await t.eval()
    await t.output()
    await t.set("address", 10922)
    await t.eval()
    await t.output()
    await t.set("address", 10923)
    await t.eval()
    await t.output()
    await t.set("address", 10924)
    await t.eval()
    await t.output()
    await t.set("address", 10925)
    await t.eval()
    await t.output()
    await t.set("address", 10926)
    await t.eval()
    await t.output()
    await t.set("address", 10927)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 10920)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 10921)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 10920)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 10921)
    await t.eval()
    await t.output()
    await t.set("address", 10922)
    await t.eval()
    await t.output()
    await t.set("address", 10923)
    await t.eval()
    await t.output()
    await t.set("address", 10924)
    await t.eval()
    await t.output()
    await t.set("address", 10925)
    await t.eval()
    await t.output()
    await t.set("address", 10926)
    await t.eval()
    await t.output()
    await t.set("address", 10927)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 10921)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 10922)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 10920)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 10921)
    await t.eval()
    await t.output()
    await t.set("address", 10922)
    await t.eval()
    await t.output()
    await t.set("address", 10923)
    await t.eval()
    await t.output()
    await t.set("address", 10924)
    await t.eval()
    await t.output()
    await t.set("address", 10925)
    await t.eval()
    await t.output()
    await t.set("address", 10926)
    await t.eval()
    await t.output()
    await t.set("address", 10927)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 10922)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 10923)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 10920)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 10921)
    await t.eval()
    await t.output()
    await t.set("address", 10922)
    await t.eval()
    await t.output()
    await t.set("address", 10923)
    await t.eval()
    await t.output()
    await t.set("address", 10924)
    await t.eval()
    await t.output()
    await t.set("address", 10925)
    await t.eval()
    await t.output()
    await t.set("address", 10926)
    await t.eval()
    await t.output()
    await t.set("address", 10927)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 10923)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 10924)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 10920)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 10921)
    await t.eval()
    await t.output()
    await t.set("address", 10922)
    await t.eval()
    await t.output()
    await t.set("address", 10923)
    await t.eval()
    await t.output()
    await t.set("address", 10924)
    await t.eval()
    await t.output()
    await t.set("address", 10925)
    await t.eval()
    await t.output()
    await t.set("address", 10926)
    await t.eval()
    await t.output()
    await t.set("address", 10927)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 10924)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 10925)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 10920)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 10921)
    await t.eval()
    await t.output()
    await t.set("address", 10922)
    await t.eval()
    await t.output()
    await t.set("address", 10923)
    await t.eval()
    await t.output()
    await t.set("address", 10924)
    await t.eval()
    await t.output()
    await t.set("address", 10925)
    await t.eval()
    await t.output()
    await t.set("address", 10926)
    await t.eval()
    await t.output()
    await t.set("address", 10927)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 10925)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 10926)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 10920)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 10921)
    await t.eval()
    await t.output()
    await t.set("address", 10922)
    await t.eval()
    await t.output()
    await t.set("address", 10923)
    await t.eval()
    await t.output()
    await t.set("address", 10924)
    await t.eval()
    await t.output()
    await t.set("address", 10925)
    await t.eval()
    await t.output()
    await t.set("address", 10926)
    await t.eval()
    await t.output()
    await t.set("address", 10927)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 10926)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 10927)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 10920)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 10921)
    await t.eval()
    await t.output()
    await t.set("address", 10922)
    await t.eval()
    await t.output()
    await t.set("address", 10923)
    await t.eval()
    await t.output()
    await t.set("address", 10924)
    await t.eval()
    await t.output()
    await t.set("address", 10925)
    await t.eval()
    await t.output()
    await t.set("address", 10926)
    await t.eval()
    await t.output()
    await t.set("address", 10927)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 10927)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 10920)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 10921)
    await t.eval()
    await t.output()
    await t.set("address", 10922)
    await t.eval()
    await t.output()
    await t.set("address", 10923)
    await t.eval()
    await t.output()
    await t.set("address", 10924)
    await t.eval()
    await t.output()
    await t.set("address", 10925)
    await t.eval()
    await t.output()
    await t.set("address", 10926)
    await t.eval()
    await t.output()
    await t.set("address", 10927)
    await t.eval()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 1365)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 3413)
    await t.eval()
    await t.output()
    await t.set("address", 5461)
    await t.eval()
    await t.output()
    await t.set("address", 7509)
    await t.eval()
    await t.output()
    await t.set("address", 9557)
    await t.eval()
    await t.output()
    await t.set("address", 11605)
    await t.eval()
    await t.output()
    await t.set("address", 13653)
    await t.eval()
    await t.output()
    await t.set("address", 15701)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("in", 21845)
    await t.set("address", 1365)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 3413)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 5461)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 7509)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 9557)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 11605)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 13653)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 15701)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 1365)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 3413)
    await t.eval()
    await t.output()
    await t.set("address", 5461)
    await t.eval()
    await t.output()
    await t.set("address", 7509)
    await t.eval()
    await t.output()
    await t.set("address", 9557)
    await t.eval()
    await t.output()
    await t.set("address", 11605)
    await t.eval()
    await t.output()
    await t.set("address", 13653)
    await t.eval()
    await t.output()
    await t.set("address", 15701)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 1365)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 1365)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 3413)
    await t.eval()
    await t.output()
    await t.set("address", 5461)
    await t.eval()
    await t.output()
    await t.set("address", 7509)
    await t.eval()
    await t.output()
    await t.set("address", 9557)
    await t.eval()
    await t.output()
    await t.set("address", 11605)
    await t.eval()
    await t.output()
    await t.set("address", 13653)
    await t.eval()
    await t.output()
    await t.set("address", 15701)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 1365)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 3413)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 1365)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 3413)
    await t.eval()
    await t.output()
    await t.set("address", 5461)
    await t.eval()
    await t.output()
    await t.set("address", 7509)
    await t.eval()
    await t.output()
    await t.set("address", 9557)
    await t.eval()
    await t.output()
    await t.set("address", 11605)
    await t.eval()
    await t.output()
    await t.set("address", 13653)
    await t.eval()
    await t.output()
    await t.set("address", 15701)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 3413)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 5461)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 1365)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 3413)
    await t.eval()
    await t.output()
    await t.set("address", 5461)
    await t.eval()
    await t.output()
    await t.set("address", 7509)
    await t.eval()
    await t.output()
    await t.set("address", 9557)
    await t.eval()
    await t.output()
    await t.set("address", 11605)
    await t.eval()
    await t.output()
    await t.set("address", 13653)
    await t.eval()
    await t.output()
    await t.set("address", 15701)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 5461)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 7509)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 1365)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 3413)
    await t.eval()
    await t.output()
    await t.set("address", 5461)
    await t.eval()
    await t.output()
    await t.set("address", 7509)
    await t.eval()
    await t.output()
    await t.set("address", 9557)
    await t.eval()
    await t.output()
    await t.set("address", 11605)
    await t.eval()
    await t.output()
    await t.set("address", 13653)
    await t.eval()
    await t.output()
    await t.set("address", 15701)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 7509)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 9557)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 1365)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 3413)
    await t.eval()
    await t.output()
    await t.set("address", 5461)
    await t.eval()
    await t.output()
    await t.set("address", 7509)
    await t.eval()
    await t.output()
    await t.set("address", 9557)
    await t.eval()
    await t.output()
    await t.set("address", 11605)
    await t.eval()
    await t.output()
    await t.set("address", 13653)
    await t.eval()
    await t.output()
    await t.set("address", 15701)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 9557)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 11605)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 1365)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 3413)
    await t.eval()
    await t.output()
    await t.set("address", 5461)
    await t.eval()
    await t.output()
    await t.set("address", 7509)
    await t.eval()
    await t.output()
    await t.set("address", 9557)
    await t.eval()
    await t.output()
    await t.set("address", 11605)
    await t.eval()
    await t.output()
    await t.set("address", 13653)
    await t.eval()
    await t.output()
    await t.set("address", 15701)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 11605)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 13653)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 1365)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 3413)
    await t.eval()
    await t.output()
    await t.set("address", 5461)
    await t.eval()
    await t.output()
    await t.set("address", 7509)
    await t.eval()
    await t.output()
    await t.set("address", 9557)
    await t.eval()
    await t.output()
    await t.set("address", 11605)
    await t.eval()
    await t.output()
    await t.set("address", 13653)
    await t.eval()
    await t.output()
    await t.set("address", 15701)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 13653)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 15701)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 1365)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 3413)
    await t.eval()
    await t.output()
    await t.set("address", 5461)
    await t.eval()
    await t.output()
    await t.set("address", 7509)
    await t.eval()
    await t.output()
    await t.set("address", 9557)
    await t.eval()
    await t.output()
    await t.set("address", 11605)
    await t.eval()
    await t.output()
    await t.set("address", 13653)
    await t.eval()
    await t.output()
    await t.set("address", 15701)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 15701)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 1365)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 3413)
    await t.eval()
    await t.output()
    await t.set("address", 5461)
    await t.eval()
    await t.output()
    await t.set("address", 7509)
    await t.eval()
    await t.output()
    await t.set("address", 9557)
    await t.eval()
    await t.output()
    await t.set("address", 11605)
    await t.eval()
    await t.output()
    await t.set("address", 13653)
    await t.eval()
    await t.output()
    await t.set("address", 15701)
    await t.eval()
    await t.output()
    await t.finish()
