## How it works

This project implements a 4-bit synchronous digital
up counter using Verilog HDL and SKY130 technology.

The counter stores a binary value between 0 and 15.
When enabled, the value increments on every rising
clock edge. After reaching 15, it rolls over to 0.

When enable is low, the counter retains its current
value. When the active-low reset is asserted, the
counter returns to zero on the next rising clock edge.

The specified clock frequency is 50 MHz.

## How to test

1. Set rst_n to 0 and apply a rising clock edge.
2. Verify that the counter output is 0000.
3. Set rst_n to 1 and Enable to 1.
4. Verify that the counter increments on each rising
   clock edge.
5. Verify that the counter rolls over from 15 to 0.
6. Set Enable to 0 and verify that the count is held.

| rst_n | Enable | Operation |
|-------|--------|-----------|
| 0 | X | Reset to zero |
| 1 | 0 | Hold current count |
| 1 | 1 | Increment count |

All operations occur on the rising clock edge.

## External hardware

None required.

## Signal assignments

| Pin | Signal | Function |
|-----|--------|----------|
| clk | Clock | Rising-edge clock |
| rst_n | Reset | Active-low reset |
| ui[0] | Enable | Counter enable |
| uo[0] | Q0 | Least significant bit |
| uo[1] | Q1 | Count bit 1 |
| uo[2] | Q2 | Count bit 2 |
| uo[3] | Q3 | Most significant bit |

All remaining dedicated outputs are assigned to zero.
The bidirectional pins are unused.
