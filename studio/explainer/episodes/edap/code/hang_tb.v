module tb;
  reg clk = 0;
  always clk = ~clk;
  initial #100 $finish;
endmodule
