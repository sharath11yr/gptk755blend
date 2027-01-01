module tb;
  reg clk = 0, d = 0; wire q;
  dff dut(.clk(clk), .d(d), .q(q));
  always #5 clk = ~clk;
  initial begin
    $dumpfile("dump.vcd"); $dumpvars(0, tb);
    #12 d = 1;
    #10 d = 0;
    #5  d = 1;
    #2  d = 0;
    #21 $finish;
  end
endmodule
