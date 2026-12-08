"""cocotb test for `Memory`, generated from 05/Memory.tst by tools/tst2cocotb.py."""

from pathlib import Path

import cocotb
from run_tests import Bench

TOP = "Memory"
CLOCKED = True

COLUMNS = [
    ("in", "D"),
    ("load", "B"),
    ("address", "B"),
    ("out", "D"),
]
CHECKED = ['out']

EXPECTED = [
    {'out': 0},
    {'out': 12345},
    {'out': 0},
    {'out': 12345},
    {'out': 0},
    {'out': -1},
    {'out': -1},
    {'out': -1},
    {'out': 12345},
    {'out': 12345},
    {'out': -1},
    {'out': 12345},
    {'out': 12345},
    {'out': 12345},
    {'out': 12345},
    {'out': 2222},
    {'out': 2222},
    {'out': 2222},
    {'out': 12345},
    {'out': 12345},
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
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 2222},
    {'out': 0},
    {'out': 1234},
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 2345},
    {'out': 0},
    {'out': 0},
    {'out': 12345},
    {'out': 0},
    {'out': 75},
    {'out': 0},
    {'out': 12345},
    {'out': 0},
    {'out': 12345},
    {'out': -1},
    {'out': -1},
    {'out': 12345},
    {'out': 12345},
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
    {'out': 0},
    {'out': 0},
    {'out': 0},
    {'out': 89},
]


@cocotb.test()
async def test_Memory(dut):
    t = Bench(dut, COLUMNS, CHECKED, EXPECTED, clocked=CLOCKED,
              program_dir=Path(__file__).parent)
    await t.start()
    await t.set("keyboard", 0)  # no key held until the script asks for one
    t.echo("Before you run this script, select the 'Screen' option from the 'View' menu")
    await t.set("in", 12345)
    await t.set("load", 1)
    await t.set("address", 8192)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 16384)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", -1)
    await t.set("load", 1)
    await t.set("address", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 9999)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 8192)
    await t.eval()
    await t.output()
    await t.set("address", 16384)
    await t.eval()
    await t.output()
    await t.set("in", 12345)
    await t.set("load", 1)
    await t.set("address", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 16384)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 2222)
    await t.set("load", 1)
    await t.set("address", 8192)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("in", 9999)
    await t.set("load", 0)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 0)
    await t.eval()
    await t.output()
    await t.set("address", 16384)
    await t.eval()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 1)
    await t.eval()
    await t.output()
    await t.set("address", 2)
    await t.eval()
    await t.output()
    await t.set("address", 4)
    await t.eval()
    await t.output()
    await t.set("address", 8)
    await t.eval()
    await t.output()
    await t.set("address", 16)
    await t.eval()
    await t.output()
    await t.set("address", 32)
    await t.eval()
    await t.output()
    await t.set("address", 64)
    await t.eval()
    await t.output()
    await t.set("address", 128)
    await t.eval()
    await t.output()
    await t.set("address", 256)
    await t.eval()
    await t.output()
    await t.set("address", 512)
    await t.eval()
    await t.output()
    await t.set("address", 1024)
    await t.eval()
    await t.output()
    await t.set("address", 2048)
    await t.eval()
    await t.output()
    await t.set("address", 4096)
    await t.eval()
    await t.output()
    await t.set("address", 8192)
    await t.eval()
    await t.output()
    await t.set("address", 4660)
    await t.set("in", 1234)
    await t.set("load", 1)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 8756)
    await t.eval()
    await t.output()
    await t.set("address", 25140)
    await t.eval()
    await t.output()
    await t.set("address", 9029)
    await t.set("in", 2345)
    await t.set("load", 1)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 837)
    await t.eval()
    await t.output()
    await t.set("address", 17221)
    await t.eval()
    await t.output()
    await t.set("in", 0)
    await t.set("load", 1)
    await t.set("address", 16384)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 24576)
    t.echo("Click the Keyboard icon and hold down the 'K' key (uppercase) until you see the next message (it should appear shortly after that) ...")
    await t.set("keyboard", 75)  # hold the key the script waits for
    while await t.read("out") != 75:
        await t.guard()
        await t.tick()
        await t.tock()
    await t.output()
    await t.set("in", 12345)
    await t.set("load", 1)
    await t.set("address", 4047)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("address", 12239)
    await t.tick()
    await t.output()
    await t.tock()
    await t.output()
    await t.set("load", 1)
    await t.set("in", -1)
    await t.set("address", 20431)
    await t.tick()
    await t.tock()
    await t.output()
    await t.set("address", 20559)
    await t.tick()
    await t.tock()
    await t.output()
    await t.set("address", 4047)
    await t.eval()
    await t.output()
    await t.set("address", 12239)
    await t.eval()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 20430)
    await t.eval()
    await t.output()
    await t.set("address", 20429)
    await t.eval()
    await t.output()
    await t.set("address", 20427)
    await t.eval()
    await t.output()
    await t.set("address", 20423)
    await t.eval()
    await t.output()
    await t.set("address", 20447)
    await t.eval()
    await t.output()
    await t.set("address", 20463)
    await t.eval()
    await t.output()
    await t.set("address", 20367)
    await t.eval()
    await t.output()
    await t.set("address", 20303)
    await t.eval()
    await t.output()
    await t.set("address", 20175)
    await t.eval()
    await t.output()
    await t.set("address", 19919)
    await t.eval()
    await t.output()
    await t.set("address", 19407)
    await t.eval()
    await t.output()
    await t.set("address", 18383)
    await t.eval()
    await t.output()
    await t.set("address", 24527)
    await t.eval()
    await t.output()
    await t.set("load", 0)
    await t.set("address", 24576)
    t.echo("Make sure you see ONLY two horizontal lines in the middle of the screen. Hold down 'Y' (uppercase) until you see the next message ...")
    await t.set("keyboard", 89)  # hold the key the script waits for
    while await t.read("out") != 89:
        await t.guard()
        await t.tick()
        await t.tock()
    await t.output()
    await t.finish()
