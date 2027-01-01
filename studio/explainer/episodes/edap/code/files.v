`include "cell.sv"
module adder #(parameter W = 4)
  (input [W-1:0] a, input [W-1:0] b, output [W:0] s);
  wire [W:0] c;
  assign c[0] = 1'b0;
  assign s[W] = c[W];
  genvar i;
  generate
    for (i = 0; i < W; i = i + 1) begin : bits
      fa f(.a(a[i]), .b(b[i]), .ci(c[i]), .s(s[i]), .co(c[i+1]));
    end
  endgenerate
endmodule
