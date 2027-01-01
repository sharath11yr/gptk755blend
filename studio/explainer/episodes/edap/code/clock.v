module digits #(parameter TOP = 59)   // 00 .. TOP, as two digits
  (input clk, input rst, input step,
   output reg [3:0] hi, output reg [3:0] lo, output carry);
  wire last = (hi == TOP/10) && (lo == TOP%10);
  assign carry = step && last;
  always @(posedge clk)
    if (rst) begin hi <= 0; lo <= 0; end
    else if (step)
      if (last) begin hi <= 0; lo <= 0; end
      else if (lo == 9) begin lo <= 0; hi <= hi + 1'b1; end
      else lo <= lo + 1'b1;
endmodule

module clock(input clk, input rst, input tick,
             output [23:0] t);
  wire m, h, unused;
  digits #(59) sec(.clk(clk), .rst(rst), .step(tick),
                   .hi(t[7:4]), .lo(t[3:0]), .carry(m));
  digits #(59) min(.clk(clk), .rst(rst), .step(m),
                   .hi(t[15:12]), .lo(t[11:8]), .carry(h));
  digits #(23) hou(.clk(clk), .rst(rst), .step(h),
                   .hi(t[23:20]), .lo(t[19:16]), .carry(unused));
endmodule
