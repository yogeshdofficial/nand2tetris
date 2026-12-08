"""cocotb test for `RAM8`, generated from 03/a/RAM8.tst by tools/tst2cocotb.py."""

from pathlib import Path

import cocotb
from run_tests import Bench

TOP = "RAM8"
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
    {'out': 11111},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 3333},
    {'out': 3333},
    {'out': 3333},
    {'out': 11111},
    {'out': 11111},
    {'out': 11111},
    {'out': 0},
    {'out': 7777},
    {'out': 7777},
    {'out': 7777},
    {'out': 3333},
    {'out': 7777},
    {'out': 0},
    {'out': 0},
    {'out': 11111},
    {'out': 0},
    {'out': 3333},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 7777},
    {'out': 0},
    {'out': 21845},
    {'out': 11111},
    {'out': 21845},
    {'out': 0},
    {'out': 21845},
    {'out': 3333},
    {'out': 21845},
    {'out': 0},
    {'out': 21845},
    {'out': 0},
    {'out': 21845},
    {'out': 0},
    {'out': 21845},
    {'out': 7777},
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
async def test_RAM8(dut):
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
    await t.set("in", 11111)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 1)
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
    await t.set("in", 3333)
    await t.set("address", 3)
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
    await t.set("address", 1)
    await t.eval()
    await t.output()
    await t.set("in", 7777)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 7)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 3)
    await t.eval()
    await t.output()
    await t.set("address", 7)
    await t.eval()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 1)
    await t.eval()
    await t.output()
    await t.set("address", 2)
    await t.eval()
    await t.output()
    await t.set("address", 3)
    await t.eval()
    await t.output()
    await t.set("address", 4)
    await t.eval()
    await t.output()
    await t.set("address", 5)
    await t.eval()
    await t.output()
    await t.set("address", 6)
    await t.eval()
    await t.output()
    await t.set("address", 7)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("in", 21845)
    await t.set("address", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 1)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 2)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 3)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 4)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 5)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 6)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 7)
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
    await t.set("address", 1)
    await t.eval()
    await t.output()
    await t.set("address", 2)
    await t.eval()
    await t.output()
    await t.set("address", 3)
    await t.eval()
    await t.output()
    await t.set("address", 4)
    await t.eval()
    await t.output()
    await t.set("address", 5)
    await t.eval()
    await t.output()
    await t.set("address", 6)
    await t.eval()
    await t.output()
    await t.set("address", 7)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 0)
    await t.set("in", 43690)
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
    await t.set("address", 1)
    await t.eval()
    await t.output()
    await t.set("address", 2)
    await t.eval()
    await t.output()
    await t.set("address", 3)
    await t.eval()
    await t.output()
    await t.set("address", 4)
    await t.eval()
    await t.output()
    await t.set("address", 5)
    await t.eval()
    await t.output()
    await t.set("address", 6)
    await t.eval()
    await t.output()
    await t.set("address", 7)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 0)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 1)
    await t.set("in", 43690)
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
    await t.set("address", 1)
    await t.eval()
    await t.output()
    await t.set("address", 2)
    await t.eval()
    await t.output()
    await t.set("address", 3)
    await t.eval()
    await t.output()
    await t.set("address", 4)
    await t.eval()
    await t.output()
    await t.set("address", 5)
    await t.eval()
    await t.output()
    await t.set("address", 6)
    await t.eval()
    await t.output()
    await t.set("address", 7)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 1)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 2)
    await t.set("in", 43690)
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
    await t.set("address", 1)
    await t.eval()
    await t.output()
    await t.set("address", 2)
    await t.eval()
    await t.output()
    await t.set("address", 3)
    await t.eval()
    await t.output()
    await t.set("address", 4)
    await t.eval()
    await t.output()
    await t.set("address", 5)
    await t.eval()
    await t.output()
    await t.set("address", 6)
    await t.eval()
    await t.output()
    await t.set("address", 7)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 2)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 3)
    await t.set("in", 43690)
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
    await t.set("address", 1)
    await t.eval()
    await t.output()
    await t.set("address", 2)
    await t.eval()
    await t.output()
    await t.set("address", 3)
    await t.eval()
    await t.output()
    await t.set("address", 4)
    await t.eval()
    await t.output()
    await t.set("address", 5)
    await t.eval()
    await t.output()
    await t.set("address", 6)
    await t.eval()
    await t.output()
    await t.set("address", 7)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 3)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 4)
    await t.set("in", 43690)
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
    await t.set("address", 1)
    await t.eval()
    await t.output()
    await t.set("address", 2)
    await t.eval()
    await t.output()
    await t.set("address", 3)
    await t.eval()
    await t.output()
    await t.set("address", 4)
    await t.eval()
    await t.output()
    await t.set("address", 5)
    await t.eval()
    await t.output()
    await t.set("address", 6)
    await t.eval()
    await t.output()
    await t.set("address", 7)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 4)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 5)
    await t.set("in", 43690)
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
    await t.set("address", 1)
    await t.eval()
    await t.output()
    await t.set("address", 2)
    await t.eval()
    await t.output()
    await t.set("address", 3)
    await t.eval()
    await t.output()
    await t.set("address", 4)
    await t.eval()
    await t.output()
    await t.set("address", 5)
    await t.eval()
    await t.output()
    await t.set("address", 6)
    await t.eval()
    await t.output()
    await t.set("address", 7)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 5)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 6)
    await t.set("in", 43690)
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
    await t.set("address", 1)
    await t.eval()
    await t.output()
    await t.set("address", 2)
    await t.eval()
    await t.output()
    await t.set("address", 3)
    await t.eval()
    await t.output()
    await t.set("address", 4)
    await t.eval()
    await t.output()
    await t.set("address", 5)
    await t.eval()
    await t.output()
    await t.set("address", 6)
    await t.eval()
    await t.output()
    await t.set("address", 7)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 6)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 7)
    await t.set("in", 43690)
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
    await t.set("address", 1)
    await t.eval()
    await t.output()
    await t.set("address", 2)
    await t.eval()
    await t.output()
    await t.set("address", 3)
    await t.eval()
    await t.output()
    await t.set("address", 4)
    await t.eval()
    await t.output()
    await t.set("address", 5)
    await t.eval()
    await t.output()
    await t.set("address", 6)
    await t.eval()
    await t.output()
    await t.set("address", 7)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 7)
    await t.set("in", 21845)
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
    await t.set("address", 1)
    await t.eval()
    await t.output()
    await t.set("address", 2)
    await t.eval()
    await t.output()
    await t.set("address", 3)
    await t.eval()
    await t.output()
    await t.set("address", 4)
    await t.eval()
    await t.output()
    await t.set("address", 5)
    await t.eval()
    await t.output()
    await t.set("address", 6)
    await t.eval()
    await t.output()
    await t.set("address", 7)
    await t.eval()
    await t.output()
    await t.finish()
