// Based on MAME arabian.cpp (Dan Boris, BSD-3-Clause)

module Arabian_SND
(
    input         reset,
    input         clk_12m,

    input         ay_addr_wr,
    input         ay_data_wr,
    input   [7:0] ay_din,

    output  [7:0] ay_ioa,
    output  [7:0] ay_iob,

    output signed [15:0] sound_out,

    output chip_pool_pkg::ay8910_i_t ay_0_i,
    input  chip_pool_pkg::ay8910_o_t ay_0_o
);

reg [2:0] div = 3'd0;
always_ff @(posedge clk_12m) begin
    div <= div + 3'd1;
end
wire cen_1m5 = (div == 3'd0);

wire ay_bdir = ay_addr_wr | ay_data_wr;
wire ay_bc1  = ay_addr_wr;

assign ay_0_i.rst    = ~reset;
assign ay_0_i.ce     = cen_1m5;
assign ay_0_i.sel    = 1'b1;
assign ay_0_i.bc2    = 1'b1;
assign ay_0_i.bdir   = ay_bdir;
assign ay_0_i.bc1    = ay_bc1;
assign ay_0_i.din    = ay_din;
assign ay_0_i.ioa_in = 8'h00;
assign ay_0_i.iob_in = 8'h00;
assign ay_0_i.ym = 1'b0;
assign ay_ioa        = ay_0_o.ioa_out;
assign ay_iob        = ay_0_o.iob_out;

// The AY's default output curve sits at -12288 with every channel off: a DC blocker (reset value = the idle level)
// takes it out. The route is 0.50 (mix 32768 = full scale).
reg signed [32:0] ay_dc;
wire signed [17:0] ay_x = $signed(ay_0_o.mix) - ay_dc[32:15];
always_ff @(posedge clk_12m) begin
    if (reset == 1'b0) ay_dc <= -33'sd402653184;
    else if (cen_1m5)  ay_dc <= ay_dc + 33'(ay_x);
end

assign sound_out = 16'(ay_x >>> 1);

endmodule
