import cocotb
from cocotb.clock import Clock
from cocotb.triggers import RisingEdge, Timer


@cocotb.test()
async def counter_test(dut):
    cocotb.start_soon(Clock(dut.clk, 10, units="ns").start())

    # Reset
    dut.reset.value = 1
    await Timer(12, units="ns")
    assert int(dut.count.value) == 0, "count should be 0 after reset"

    # Release reset and check 20 counts (includes wraparound)
    dut.reset.value = 0
    expected = 0
    for _ in range(20):
        await RisingEdge(dut.clk)
        await Timer(1, units="ns")
        expected = (expected + 1) % 16
        assert int(dut.count.value) == expected, \
            f"count = {int(dut.count.value)}, expected {expected}"