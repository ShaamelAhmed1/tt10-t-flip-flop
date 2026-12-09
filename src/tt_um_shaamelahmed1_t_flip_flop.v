
`default_nettype none

module tt_um_shaamelahmed1_t_flip_flop (
    input  wire [7:0] ui_in,
    output wire [7:0] uo_out,
    input  wire [7:0] uio_in,
    output wire [7:0] uio_out,
    output wire [7:0] uio_oe,
    input  wire ena,
    input  wire clk,
    input  wire rst_n
);

    wire tin = ui_in[0];

    wire q;
    wire qbar;
    reg tq;

    always @(posedge clk or negedge rst_n)
    begin
        if (!rst_n)
            tq <= 1'b0;
        else if (tin)
            tq <= ~tq;
    end

    assign q = tq;
    assign qbar = ~q;

    assign uo_out[0] = q;
    assign uo_out[1] = qbar;
    assign uo_out[7:2] = 6'b0;

    assign uio_out = 8'b0;
    assign uio_oe  = 8'b0;

    wire _unused = &{ena, ui_in[7:1],
                     uio_in, 1'b0};

endmodule
