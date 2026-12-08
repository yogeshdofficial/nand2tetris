"""cocotb test for `RAM512`, generated from 03/b/RAM512.tst by tools/tst2cocotb.py."""

from pathlib import Path

import cocotb
from run_tests import Bench

TOP = "RAM512"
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
    {'out': 13099},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 4729},
    {'out': 4729},
    {'out': 4729},
    {'out': 13099},
    {'out': 13099},
    {'out': 13099},
    {'out': 0},
    {'out': 5119},
    {'out': 5119},
    {'out': 5119},
    {'out': 4729},
    {'out': 5119},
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
    {'out': 21845},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 0},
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
async def test_RAM512(dut):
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
    await t.set("in", 13099)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 130)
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
    await t.set("in", 4729)
    await t.set("address", 472)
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
    await t.set("address", 130)
    await t.eval()
    await t.output()
    await t.set("in", 5119)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 511)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 472)
    await t.eval()
    await t.output()
    await t.set("address", 511)
    await t.eval()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 168)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 169)
    await t.eval()
    await t.output()
    await t.set("address", 170)
    await t.eval()
    await t.output()
    await t.set("address", 171)
    await t.eval()
    await t.output()
    await t.set("address", 172)
    await t.eval()
    await t.output()
    await t.set("address", 173)
    await t.eval()
    await t.output()
    await t.set("address", 174)
    await t.eval()
    await t.output()
    await t.set("address", 175)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("in", 21845)
    await t.set("address", 168)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 169)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 170)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 171)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 172)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 173)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 174)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 175)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 168)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 169)
    await t.eval()
    await t.output()
    await t.set("address", 170)
    await t.eval()
    await t.output()
    await t.set("address", 171)
    await t.eval()
    await t.output()
    await t.set("address", 172)
    await t.eval()
    await t.output()
    await t.set("address", 173)
    await t.eval()
    await t.output()
    await t.set("address", 174)
    await t.eval()
    await t.output()
    await t.set("address", 175)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 168)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 168)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 169)
    await t.eval()
    await t.output()
    await t.set("address", 170)
    await t.eval()
    await t.output()
    await t.set("address", 171)
    await t.eval()
    await t.output()
    await t.set("address", 172)
    await t.eval()
    await t.output()
    await t.set("address", 173)
    await t.eval()
    await t.output()
    await t.set("address", 174)
    await t.eval()
    await t.output()
    await t.set("address", 175)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 168)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 169)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 168)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 169)
    await t.eval()
    await t.output()
    await t.set("address", 170)
    await t.eval()
    await t.output()
    await t.set("address", 171)
    await t.eval()
    await t.output()
    await t.set("address", 172)
    await t.eval()
    await t.output()
    await t.set("address", 173)
    await t.eval()
    await t.output()
    await t.set("address", 174)
    await t.eval()
    await t.output()
    await t.set("address", 175)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 169)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 170)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 168)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 169)
    await t.eval()
    await t.output()
    await t.set("address", 170)
    await t.eval()
    await t.output()
    await t.set("address", 171)
    await t.eval()
    await t.output()
    await t.set("address", 172)
    await t.eval()
    await t.output()
    await t.set("address", 173)
    await t.eval()
    await t.output()
    await t.set("address", 174)
    await t.eval()
    await t.output()
    await t.set("address", 175)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 170)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 171)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 168)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 169)
    await t.eval()
    await t.output()
    await t.set("address", 170)
    await t.eval()
    await t.output()
    await t.set("address", 171)
    await t.eval()
    await t.output()
    await t.set("address", 172)
    await t.eval()
    await t.output()
    await t.set("address", 173)
    await t.eval()
    await t.output()
    await t.set("address", 174)
    await t.eval()
    await t.output()
    await t.set("address", 175)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 171)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 172)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 168)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 169)
    await t.eval()
    await t.output()
    await t.set("address", 170)
    await t.eval()
    await t.output()
    await t.set("address", 171)
    await t.eval()
    await t.output()
    await t.set("address", 172)
    await t.eval()
    await t.output()
    await t.set("address", 173)
    await t.eval()
    await t.output()
    await t.set("address", 174)
    await t.eval()
    await t.output()
    await t.set("address", 175)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 172)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 173)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 168)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 169)
    await t.eval()
    await t.output()
    await t.set("address", 170)
    await t.eval()
    await t.output()
    await t.set("address", 171)
    await t.eval()
    await t.output()
    await t.set("address", 172)
    await t.eval()
    await t.output()
    await t.set("address", 173)
    await t.eval()
    await t.output()
    await t.set("address", 174)
    await t.eval()
    await t.output()
    await t.set("address", 175)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 173)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 174)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 168)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 169)
    await t.eval()
    await t.output()
    await t.set("address", 170)
    await t.eval()
    await t.output()
    await t.set("address", 171)
    await t.eval()
    await t.output()
    await t.set("address", 172)
    await t.eval()
    await t.output()
    await t.set("address", 173)
    await t.eval()
    await t.output()
    await t.set("address", 174)
    await t.eval()
    await t.output()
    await t.set("address", 175)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 174)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 175)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 168)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 169)
    await t.eval()
    await t.output()
    await t.set("address", 170)
    await t.eval()
    await t.output()
    await t.set("address", 171)
    await t.eval()
    await t.output()
    await t.set("address", 172)
    await t.eval()
    await t.output()
    await t.set("address", 173)
    await t.eval()
    await t.output()
    await t.set("address", 174)
    await t.eval()
    await t.output()
    await t.set("address", 175)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 175)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 168)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 169)
    await t.eval()
    await t.output()
    await t.set("address", 170)
    await t.eval()
    await t.output()
    await t.set("address", 171)
    await t.eval()
    await t.output()
    await t.set("address", 172)
    await t.eval()
    await t.output()
    await t.set("address", 173)
    await t.eval()
    await t.output()
    await t.set("address", 174)
    await t.eval()
    await t.output()
    await t.set("address", 175)
    await t.eval()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 42)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 106)
    await t.eval()
    await t.output()
    await t.set("address", 170)
    await t.eval()
    await t.output()
    await t.set("address", 234)
    await t.eval()
    await t.output()
    await t.set("address", 298)
    await t.eval()
    await t.output()
    await t.set("address", 362)
    await t.eval()
    await t.output()
    await t.set("address", 426)
    await t.eval()
    await t.output()
    await t.set("address", 490)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("in", 21845)
    await t.set("address", 42)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 106)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 170)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 234)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 298)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 362)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 426)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 490)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 42)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 106)
    await t.eval()
    await t.output()
    await t.set("address", 170)
    await t.eval()
    await t.output()
    await t.set("address", 234)
    await t.eval()
    await t.output()
    await t.set("address", 298)
    await t.eval()
    await t.output()
    await t.set("address", 362)
    await t.eval()
    await t.output()
    await t.set("address", 426)
    await t.eval()
    await t.output()
    await t.set("address", 490)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 42)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 42)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 106)
    await t.eval()
    await t.output()
    await t.set("address", 170)
    await t.eval()
    await t.output()
    await t.set("address", 234)
    await t.eval()
    await t.output()
    await t.set("address", 298)
    await t.eval()
    await t.output()
    await t.set("address", 362)
    await t.eval()
    await t.output()
    await t.set("address", 426)
    await t.eval()
    await t.output()
    await t.set("address", 490)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 42)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 106)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 42)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 106)
    await t.eval()
    await t.output()
    await t.set("address", 170)
    await t.eval()
    await t.output()
    await t.set("address", 234)
    await t.eval()
    await t.output()
    await t.set("address", 298)
    await t.eval()
    await t.output()
    await t.set("address", 362)
    await t.eval()
    await t.output()
    await t.set("address", 426)
    await t.eval()
    await t.output()
    await t.set("address", 490)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 106)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 170)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 42)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 106)
    await t.eval()
    await t.output()
    await t.set("address", 170)
    await t.eval()
    await t.output()
    await t.set("address", 234)
    await t.eval()
    await t.output()
    await t.set("address", 298)
    await t.eval()
    await t.output()
    await t.set("address", 362)
    await t.eval()
    await t.output()
    await t.set("address", 426)
    await t.eval()
    await t.output()
    await t.set("address", 490)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 170)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 234)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 42)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 106)
    await t.eval()
    await t.output()
    await t.set("address", 170)
    await t.eval()
    await t.output()
    await t.set("address", 234)
    await t.eval()
    await t.output()
    await t.set("address", 298)
    await t.eval()
    await t.output()
    await t.set("address", 362)
    await t.eval()
    await t.output()
    await t.set("address", 426)
    await t.eval()
    await t.output()
    await t.set("address", 490)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 234)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 298)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 42)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 106)
    await t.eval()
    await t.output()
    await t.set("address", 170)
    await t.eval()
    await t.output()
    await t.set("address", 234)
    await t.eval()
    await t.output()
    await t.set("address", 298)
    await t.eval()
    await t.output()
    await t.set("address", 362)
    await t.eval()
    await t.output()
    await t.set("address", 426)
    await t.eval()
    await t.output()
    await t.set("address", 490)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 298)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 362)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 42)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 106)
    await t.eval()
    await t.output()
    await t.set("address", 170)
    await t.eval()
    await t.output()
    await t.set("address", 234)
    await t.eval()
    await t.output()
    await t.set("address", 298)
    await t.eval()
    await t.output()
    await t.set("address", 362)
    await t.eval()
    await t.output()
    await t.set("address", 426)
    await t.eval()
    await t.output()
    await t.set("address", 490)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 362)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 426)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 42)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 106)
    await t.eval()
    await t.output()
    await t.set("address", 170)
    await t.eval()
    await t.output()
    await t.set("address", 234)
    await t.eval()
    await t.output()
    await t.set("address", 298)
    await t.eval()
    await t.output()
    await t.set("address", 362)
    await t.eval()
    await t.output()
    await t.set("address", 426)
    await t.eval()
    await t.output()
    await t.set("address", 490)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 426)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 490)
    await t.set("in", 43690)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 42)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 106)
    await t.eval()
    await t.output()
    await t.set("address", 170)
    await t.eval()
    await t.output()
    await t.set("address", 234)
    await t.eval()
    await t.output()
    await t.set("address", 298)
    await t.eval()
    await t.output()
    await t.set("address", 362)
    await t.eval()
    await t.output()
    await t.set("address", 426)
    await t.eval()
    await t.output()
    await t.set("address", 490)
    await t.eval()
    await t.output()
    await t.set("load", 1)
    await t.set("address", 490)
    await t.set("in", 21845)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 42)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 106)
    await t.eval()
    await t.output()
    await t.set("address", 170)
    await t.eval()
    await t.output()
    await t.set("address", 234)
    await t.eval()
    await t.output()
    await t.set("address", 298)
    await t.eval()
    await t.output()
    await t.set("address", 362)
    await t.eval()
    await t.output()
    await t.set("address", 426)
    await t.eval()
    await t.output()
    await t.set("address", 490)
    await t.eval()
    await t.output()
    await t.finish()
