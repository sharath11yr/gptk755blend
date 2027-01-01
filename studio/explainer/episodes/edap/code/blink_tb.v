module tb;
  reg clk = 0, rst = 1; wire led;
  blink #(.N(4)) dut(.clk(clk), .rst(rst), .led(led));
  always #5 clk = ~clk;
  initial begin
    $dumpfile("dump.vcd"); $dumpvars(0, tb);
    #12 rst = 0;
    #200 $finish;
  end
endmodule
