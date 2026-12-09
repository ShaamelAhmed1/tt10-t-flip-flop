
## How it works

This project implements a T Flip-Flop using Verilog
and the Tiny Tapeout SKY130 ASIC design flow.

The T Flip-Flop is a sequential logic circuit that
stores one bit of information. Its output changes
according to the toggle input and the rising edge
of the clock.

When T is 0, the output retains its previous state.
When T is 1, the output toggles at every rising
clock edge.

The circuit provides two complementary outputs:

- q: Current output state.
- qbar: Complement of the current output state.

An asynchronous active-low reset is used to initialize
q to 0 and qbar to 1, independently of the clock.

## How to test

Apply different values to the toggle input and observe
the output at each rising clock edge. Compare the
results with the expected state table below.

| T | Present Q | Next Q | Next Qbar | Operation |
|---|---|---|---|---|
| 0 | 0 | 0 | 1 | Hold |
| 0 | 1 | 1 | 0 | Hold |
| 1 | 0 | 1 | 0 | Toggle |
| 1 | 1 | 0 | 1 | Toggle |

The state table assumes that reset is inactive.

When rst_n is 0, the output q is reset to 0 and
qbar becomes 1, regardless of the clock or toggle
input.

Functional verification is performed using a Python
cocotb testbench to verify the hold, toggle, and
asynchronous reset operations.

The generated simulation waveform can be viewed
using the Surfer waveform viewer.

## External hardware

None.

## References

Ihfaz Islam and Harpreet Singh,
Verilog to Digital Chip Introductory Lab Manual Part 2,
Lab 2 - Design of a T Flip-Flop from Verilog to Digital Chip.

ISBN-13: 979-8293489596.
