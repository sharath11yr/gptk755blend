module tb;
  reg clk = 0, rst = 1, press = 0;
  reg [3:0] key = 0;
  wire open, alarm;
  lock dut(clk, rst, press, key, open, alarm);
  wire [2:0] pos = dut.pos;
  always #5 clk = ~clk;
  initial begin
    $dumpfile("dump.vcd"); $dumpvars(0, tb);
    @(negedge clk) rst = 0;
    @(negedge clk) press = 1; key = 2;
    @(negedge clk) key = 7;
    @(negedge clk) key = 1;
    @(negedge clk) key = 9;
    @(negedge clk) press = 0; key = 0;
    #20 $finish;
  end
endmodule
