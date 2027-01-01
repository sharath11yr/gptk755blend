module tb;
  reg clk=0, rst=1; wire [7:0] out; wire show, halt;
  cpu dut(.clk(clk), .rst(rst), .out(out),
          .show(show), .halt(halt));
  always #5 clk = ~clk;
  always @(negedge clk) if (show) $write("%0d ", out);
  initial begin
    $dumpfile("dump.vcd"); $dumpvars(0, tb);
    #12 rst = 0;
    wait (halt);
    $display("\nstopped after %0d clocks", ($time - 12) / 10);
    $finish;
  end
endmodule
