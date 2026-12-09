
import cocotb
from cocotb.triggers import Timer


@cocotb.test()
async def test_project(dut):

    dut._log.info("Start T Flip-Flop test")

    dut.ena.value = 1
    dut.clk.value = 0
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 1

    await Timer(5, units="us")

    # Initial asynchronous reset
    dut.rst_n.value = 0
    await Timer(5, units="us")

    def check_output(q):
        expected = q | ((1 - q) << 1)

        assert int(dut.uo_out.value) == expected
        assert int(dut.uio_out.value) == 0
        assert int(dut.uio_oe.value) == 0

    q = 0
    check_output(q)

    dut.rst_n.value = 1

    # Verify hold and toggle operations
    test_sequence = [0, 0, 1, 1, 1, 0, 0, 1, 0, 1]

    for T in test_sequence:

        dut.clk.value = 0
        dut.ui_in.value = T

        await Timer(5, units="us")
        check_output(q)

        present_q = q

        dut.clk.value = 1
        await Timer(5, units="us")

        q = present_q ^ T
        check_output(q)

        dut._log.info(
            f"PASS: T={T}, Present Q={present_q}, "
            f"Next Q={q}, Qbar={1-q}"
        )

    # Verify asynchronous reset without a clock edge
    dut.clk.value = 0
    await Timer(5, units="us")
    check_output(1)

    dut.rst_n.value = 0
    await Timer(5, units="us")
    check_output(0)

    # Verify reset overrides the toggle input
    dut.ui_in.value = 1
    dut.clk.value = 1
    await Timer(5, units="us")
    check_output(0)

    # Release reset while clock is low
    dut.clk.value = 0
    await Timer(5, units="us")

    dut.rst_n.value = 1
    await Timer(5, units="us")
    check_output(0)

    # Verify normal operation resumes
    dut.clk.value = 1
    await Timer(5, units="us")
    check_output(1)

    dut._log.info("All T Flip-Flop tests passed")
