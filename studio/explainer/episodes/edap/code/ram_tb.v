module tb;
  reg clk=0, we=0; reg [3:0] addr=0;
  reg [7:0] din=0; wire [7:0] dout;
  ram dut(.clk(clk), .we(we), .addr(addr),
          .din(din), .dout(dout));
  always #5 clk = ~clk;
  initial begin
    $dumpfile("dump.vcd"); $dumpvars(0, tb);
    @(negedge clk) we = 1;
    addr = 3; din = 8'd42; @(negedge clk);
    addr = 7; din = 8'd99; @(negedge clk);
    we = 0;
    addr = 3; @(negedge clk) $display("box 3: %0d", dout);
    addr = 7; @(negedge clk) $display("box 7: %0d", dout);
    addr = 5; @(negedge clk) $display("box 5: %0d", dout);
    $finish;
  end
endmodule
