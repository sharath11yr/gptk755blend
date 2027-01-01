`timescale 1ns/1ns
module alu(input [7:0] a, input [7:0] b, input [2:0] op,
           output reg [7:0] y, output zero);
  always @(*)
    case (op)
      3'd0: y = a + b;
      3'd1: y = a - b;
      3'd2: y = a & b;
      3'd3: y = a | b;
      3'd4: y = a ^ b;
      3'd5: y = {7'd0, a < b};
      default: y = 8'd0;
    endcase
  assign zero = (y == 8'd0);
endmodule
