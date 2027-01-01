module demo(input en, input [7:0] a, input [7:0] b,
            output [7:0] y, output reg [7:0] q);
  assign y = a + b + 9'd1;
  always @(*)
    if (en) q = a;
endmodule
