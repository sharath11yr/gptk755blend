module tb;
  reg clk = 0;
  always #5 clk = ~clk;
  initial begin
    $display("hello");
    #100 $display("done");
  end
endmodule
