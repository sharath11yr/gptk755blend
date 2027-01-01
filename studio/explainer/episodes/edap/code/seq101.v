// out is 1 when the last three bits were 1, 0, 1 (overlap allowed)
module seq101(input clk, input rst, input d, output hit);
  localparam IDLE=2'd0, S1=2'd1, S10=2'd2, S101=2'd3;
  reg [1:0] s;
  always @(posedge clk)
    if (rst) s <= IDLE;
    else case (s)
      IDLE: s <= d ? S1 : IDLE;
      S1:   s <= d ? S1 : S10;
      S10:  s <= d ? S101 : IDLE;
      S101: s <= d ? S1 : S10;
    endcase
  assign hit = (s == S101);
endmodule
