module tb;
  reg clk = 0, rst = 1, en = 1; wire [3:0] q;
  counter dut(.clk(clk), .rst(rst), .en(en), .q(q));
  always #5 clk = ~clk;
  initial begin
    $dumpfile("dump.vcd"); $dumpvars(0, tb);
    #12 rst = 0;
    #50 en = 0;
    #20 en = 1;
    #140 $display("q = %0d", q);
    $finish;
  end
endmodule
