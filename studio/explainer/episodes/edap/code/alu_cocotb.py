import random
import cocotb
from cocotb.triggers import Timer

@cocotb.test()
async def plus(dut):
    for _ in range(100):
        a, b = random.randrange(256), random.randrange(256)
        dut.a.value, dut.b.value, dut.op.value = a, b, 0
        await Timer(1, "ns")
        assert dut.y.value == (a + b) % 256
