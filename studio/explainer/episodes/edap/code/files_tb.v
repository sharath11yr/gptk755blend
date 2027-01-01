`include "defs.vh"
module tb;
  reg [`W-1:0] a = 9, b = 8;
  wire [`W:0] s;
  adder #(.W(`W)) dut(.a(a), .b(b), .s(s));
  initial begin
    #10 $display("%0d bits: %0d + %0d = %0d", `W, a, b, s);
    $finish;
  end
endmodule
