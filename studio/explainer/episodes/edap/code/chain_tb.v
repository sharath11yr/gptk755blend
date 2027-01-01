module tb;
  reg clk = 0, d = 0; wire a, b;
  two dut(.clk(clk), .d(d), .a(a), .b(b));
  always #5 clk = ~clk;
  initial begin
    $dumpfile("dump.vcd"); $dumpvars(0, tb);
    #28 d = 1;
    #10 d = 0;
    #32 $finish;
  end
endmodule
