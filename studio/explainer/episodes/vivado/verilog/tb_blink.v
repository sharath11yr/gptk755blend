`timescale 1ns / 1ps
module tb;
  reg  clk = 0;
  wire led;

  blink #(.N(4)) uut (.clk(clk), .led(led));

  always #5 clk = ~clk;

  initial begin
    repeat (8) @(posedge clk);
    #1;
    if (led === 1) $display("OK, led = 1 at %0t ps", $time);
    else           $display("WRONG, led = %b", led);
  end
endmodule
