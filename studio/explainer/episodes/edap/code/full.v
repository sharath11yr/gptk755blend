module full(input a, input b, input ci,
            output s, output co);
  assign s  = a ^ b ^ ci;
  assign co = (a & b) | (ci & (a ^ b));
endmodule

module add4(input [3:0] a, input [3:0] b,
            output [4:0] sum);
  wire [3:1] c;
  full f0(.a(a[0]), .b(b[0]), .ci(1'b0), .s(sum[0]), .co(c[1]));
  full f1(.a(a[1]), .b(b[1]), .ci(c[1]), .s(sum[1]), .co(c[2]));
  full f2(.a(a[2]), .b(b[2]), .ci(c[2]), .s(sum[2]), .co(c[3]));
  full f3(.a(a[3]), .b(b[3]), .ci(c[3]), .s(sum[3]), .co(sum[4]));
endmodule
