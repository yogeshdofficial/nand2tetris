"""cocotb test for `RAM4K`, generated from 03/b/RAM4K.tst by tools/tst2cocotb.py."""

from pathlib import Path

import cocotb
from run_tests import Bench

TOP = "RAM4K"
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
    {'out': 1111},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 3513},
    {'out': 3513},
    {'out': 3513},
    {'out': 1111},
    {'out': 1111},
    {'out': 1111},
    {'out': 0},
    {'out': 4095},
    {'out': 4095},
    {'out': 4095},
    {'out': 3513},
    {'out': 4095},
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
async def test_RAM4K(dut):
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
    await t.set("in", 1111)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 1111)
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
    await t.set("in", 3513)
    await t.set("address", 3513)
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
    await t.set("address", 1111)
    await t.eval()
    await t.output()
    await t.set("in", 4095)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 4095)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 3513)
    await t.eval()
    await t.output()
    await t.set("address", 4095)
    await t.eval()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 2728)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 2729)
    await t.eval()
    await t.output()
    await t.set("address", 2730)
    await t.eval()
    await t.output()
    await t.set("address", 2731)
    await t.eval()
    await t.output()
    await t.set("address", 2732)
    await t.eval()
    await t.output()
    await t.set("address", 2733)
    await t.eval()
    await t.output()
    await t.set("address", 2734)
    await t.eval()
    await t.output()
    await t.set("address", 2735)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("in", 21845)
    await t.set("address", 2728)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 2729)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 2730)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 2731)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 2732)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 2733)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 2734)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 2735)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 2728)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 2729)
    await t.eval()
    await t.output()
    await t.set("address", 2730)
    await t.eval()
    await t.output()
    await t.set("address", 2731)
    await t.eval()
    await t.output()
    await t.set("address", 2732)
    await t.eval()
    await t.output()
    await t.set("address", 2733)
    await t.eval()
    await t.output()
    await t.set("address", 2734)
    await t.eval()
    await t.output()
    await t.set("address", 2735)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 2728)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 2728)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 2729)
    await t.eval()
    await t.output()
    await t.set("address", 2730)
    await t.eval()
    await t.output()
    await t.set("address", 2731)
    await t.eval()
    await t.output()
    await t.set("address", 2732)
    await t.eval()
    await t.output()
    await t.set("address", 2733)
    await t.eval()
    await t.output()
    await t.set("address", 2734)
    await t.eval()
    await t.output()
    await t.set("address", 2735)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 2728)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 2729)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 2728)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 2729)
    await t.eval()
    await t.output()
    await t.set("address", 2730)
    await t.eval()
    await t.output()
    await t.set("address", 2731)
    await t.eval()
    await t.output()
    await t.set("address", 2732)
    await t.eval()
    await t.output()
    await t.set("address", 2733)
    await t.eval()
    await t.output()
    await t.set("address", 2734)
    await t.eval()
    await t.output()
    await t.set("address", 2735)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 2729)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 2730)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 2728)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 2729)
    await t.eval()
    await t.output()
    await t.set("address", 2730)
    await t.eval()
    await t.output()
    await t.set("address", 2731)
    await t.eval()
    await t.output()
    await t.set("address", 2732)
    await t.eval()
    await t.output()
    await t.set("address", 2733)
    await t.eval()
    await t.output()
    await t.set("address", 2734)
    await t.eval()
    await t.output()
    await t.set("address", 2735)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 2730)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 2731)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 2728)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 2729)
    await t.eval()
    await t.output()
    await t.set("address", 2730)
    await t.eval()
    await t.output()
    await t.set("address", 2731)
    await t.eval()
    await t.output()
    await t.set("address", 2732)
    await t.eval()
    await t.output()
    await t.set("address", 2733)
    await t.eval()
    await t.output()
    await t.set("address", 2734)
    await t.eval()
    await t.output()
    await t.set("address", 2735)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 2731)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 2732)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 2728)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 2729)
    await t.eval()
    await t.output()
    await t.set("address", 2730)
    await t.eval()
    await t.output()
    await t.set("address", 2731)
    await t.eval()
    await t.output()
    await t.set("address", 2732)
    await t.eval()
    await t.output()
    await t.set("address", 2733)
    await t.eval()
    await t.output()
    await t.set("address", 2734)
    await t.eval()
    await t.output()
    await t.set("address", 2735)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 2732)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 2733)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 2728)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 2729)
    await t.eval()
    await t.output()
    await t.set("address", 2730)
    await t.eval()
    await t.output()
    await t.set("address", 2731)
    await t.eval()
    await t.output()
    await t.set("address", 2732)
    await t.eval()
    await t.output()
    await t.set("address", 2733)
    await t.eval()
    await t.output()
    await t.set("address", 2734)
    await t.eval()
    await t.output()
    await t.set("address", 2735)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 2733)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 2734)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 2728)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 2729)
    await t.eval()
    await t.output()
    await t.set("address", 2730)
    await t.eval()
    await t.output()
    await t.set("address", 2731)
    await t.eval()
    await t.output()
    await t.set("address", 2732)
    await t.eval()
    await t.output()
    await t.set("address", 2733)
    await t.eval()
    await t.output()
    await t.set("address", 2734)
    await t.eval()
    await t.output()
    await t.set("address", 2735)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 2734)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 2735)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 2728)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 2729)
    await t.eval()
    await t.output()
    await t.set("address", 2730)
    await t.eval()
    await t.output()
    await t.set("address", 2731)
    await t.eval()
    await t.output()
    await t.set("address", 2732)
    await t.eval()
    await t.output()
    await t.set("address", 2733)
    await t.eval()
    await t.output()
    await t.set("address", 2734)
    await t.eval()
    await t.output()
    await t.set("address", 2735)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 2735)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 2728)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 2729)
    await t.eval()
    await t.output()
    await t.set("address", 2730)
    await t.eval()
    await t.output()
    await t.set("address", 2731)
    await t.eval()
    await t.output()
    await t.set("address", 2732)
    await t.eval()
    await t.output()
    await t.set("address", 2733)
    await t.eval()
    await t.output()
    await t.set("address", 2734)
    await t.eval()
    await t.output()
    await t.set("address", 2735)
    await t.eval()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 341)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 853)
    await t.eval()
    await t.output()
    await t.set("address", 1365)
    await t.eval()
    await t.output()
    await t.set("address", 1877)
    await t.eval()
    await t.output()
    await t.set("address", 2389)
    await t.eval()
    await t.output()
    await t.set("address", 2901)
    await t.eval()
    await t.output()
    await t.set("address", 3413)
    await t.eval()
    await t.output()
    await t.set("address", 3925)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("in", 21845)
    await t.set("address", 341)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 853)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 1365)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 1877)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 2389)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 2901)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 3413)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 3925)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 341)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 853)
    await t.eval()
    await t.output()
    await t.set("address", 1365)
    await t.eval()
    await t.output()
    await t.set("address", 1877)
    await t.eval()
    await t.output()
    await t.set("address", 2389)
    await t.eval()
    await t.output()
    await t.set("address", 2901)
    await t.eval()
    await t.output()
    await t.set("address", 3413)
    await t.eval()
    await t.output()
    await t.set("address", 3925)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 341)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 341)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 853)
    await t.eval()
    await t.output()
    await t.set("address", 1365)
    await t.eval()
    await t.output()
    await t.set("address", 1877)
    await t.eval()
    await t.output()
    await t.set("address", 2389)
    await t.eval()
    await t.output()
    await t.set("address", 2901)
    await t.eval()
    await t.output()
    await t.set("address", 3413)
    await t.eval()
    await t.output()
    await t.set("address", 3925)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 341)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 853)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 341)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 853)
    await t.eval()
    await t.output()
    await t.set("address", 1365)
    await t.eval()
    await t.output()
    await t.set("address", 1877)
    await t.eval()
    await t.output()
    await t.set("address", 2389)
    await t.eval()
    await t.output()
    await t.set("address", 2901)
    await t.eval()
    await t.output()
    await t.set("address", 3413)
    await t.eval()
    await t.output()
    await t.set("address", 3925)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 853)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 1365)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 341)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 853)
    await t.eval()
    await t.output()
    await t.set("address", 1365)
    await t.eval()
    await t.output()
    await t.set("address", 1877)
    await t.eval()
    await t.output()
    await t.set("address", 2389)
    await t.eval()
    await t.output()
    await t.set("address", 2901)
    await t.eval()
    await t.output()
    await t.set("address", 3413)
    await t.eval()
    await t.output()
    await t.set("address", 3925)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 1365)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 1877)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 341)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 853)
    await t.eval()
    await t.output()
    await t.set("address", 1365)
    await t.eval()
    await t.output()
    await t.set("address", 1877)
    await t.eval()
    await t.output()
    await t.set("address", 2389)
    await t.eval()
    await t.output()
    await t.set("address", 2901)
    await t.eval()
    await t.output()
    await t.set("address", 3413)
    await t.eval()
    await t.output()
    await t.set("address", 3925)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 1877)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 2389)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 341)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 853)
    await t.eval()
    await t.output()
    await t.set("address", 1365)
    await t.eval()
    await t.output()
    await t.set("address", 1877)
    await t.eval()
    await t.output()
    await t.set("address", 2389)
    await t.eval()
    await t.output()
    await t.set("address", 2901)
    await t.eval()
    await t.output()
    await t.set("address", 3413)
    await t.eval()
    await t.output()
    await t.set("address", 3925)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 2389)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 2901)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 341)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 853)
    await t.eval()
    await t.output()
    await t.set("address", 1365)
    await t.eval()
    await t.output()
    await t.set("address", 1877)
    await t.eval()
    await t.output()
    await t.set("address", 2389)
    await t.eval()
    await t.output()
    await t.set("address", 2901)
    await t.eval()
    await t.output()
    await t.set("address", 3413)
    await t.eval()
    await t.output()
    await t.set("address", 3925)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 2901)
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
    await t.set("address", 341)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 853)
    await t.eval()
    await t.output()
    await t.set("address", 1365)
    await t.eval()
    await t.output()
    await t.set("address", 1877)
    await t.eval()
    await t.output()
    await t.set("address", 2389)
    await t.eval()
    await t.output()
    await t.set("address", 2901)
    await t.eval()
    await t.output()
    await t.set("address", 3413)
    await t.eval()
    await t.output()
    await t.set("address", 3925)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 3413)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 3925)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 341)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 853)
    await t.eval()
    await t.output()
    await t.set("address", 1365)
    await t.eval()
    await t.output()
    await t.set("address", 1877)
    await t.eval()
    await t.output()
    await t.set("address", 2389)
    await t.eval()
    await t.output()
    await t.set("address", 2901)
    await t.eval()
    await t.output()
    await t.set("address", 3413)
    await t.eval()
    await t.output()
    await t.set("address", 3925)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 3925)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 341)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 853)
    await t.eval()
    await t.output()
    await t.set("address", 1365)
    await t.eval()
    await t.output()
    await t.set("address", 1877)
    await t.eval()
    await t.output()
    await t.set("address", 2389)
    await t.eval()
    await t.output()
    await t.set("address", 2901)
    await t.eval()
    await t.output()
    await t.set("address", 3413)
    await t.eval()
    await t.output()
    await t.set("address", 3925)
    await t.eval()
    await t.output()
    await t.finish()
