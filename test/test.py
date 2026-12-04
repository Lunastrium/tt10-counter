# SPDX-FileCopyrightText: © 2024 Tiny Tapeout
# SPDX-License-Identifier: Apache-2.0

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles, FallingEdge, Timer


@cocotb.test()
async def test_project(dut):
    dut._log.info("Starting 4-bit counter test")

    # Set clock frequency to 50 MHz
    clock = Clock(dut.clk, 20, units="ns")
    cocotb.start_soon(clock.start())

    # Initialize inputs
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0

    # Verify active-low reset
    await ClockCycles(dut.clk, 3)
    await Timer(1, units="ns")
    assert int(dut.uo_out.value) == 0

    # Release reset and enable counter
    await FallingEdge(dut.clk)
    dut.rst_n.value = 1
    dut.ui_in.value = 1

    # Verify counting and rollover
    for i in range(1, 21):
        await ClockCycles(dut.clk, 1)
        await Timer(1, units="ns")

        expected = i % 16
        actual = int(dut.uo_out.value)

        assert actual == expected, (
            f"Expected {expected}, got {actual}"
        )

        dut._log.info(f"PASS: Count = {actual}")

    # Disable counter and verify state retention
    await FallingEdge(dut.clk)
    dut.ui_in.value = 0

    for i in range(5):
        await ClockCycles(dut.clk, 1)
        await Timer(1, units="ns")
        assert int(dut.uo_out.value) == 4

    dut._log.info("PASS: Counter holds when disabled")

    # Reset counter again
    await FallingEdge(dut.clk)
    dut.rst_n.value = 0

    await ClockCycles(dut.clk, 2)
    await Timer(1, units="ns")
    assert int(dut.uo_out.value) == 0

    dut._log.info("PASS: Counter reset")
    dut._log.info("All counter tests passed")
