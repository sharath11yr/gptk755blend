module adder(input [3:0] a, input [3:0] b,
             output [4:0] s);
  always @(*) s = a + b;
endmodule
