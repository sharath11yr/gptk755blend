module tb;
  reg clk = 0;
  reg [3:0] n;            // no reset!
  always #5 clk = ~clk;
  always @(posedge clk)
    n <= n + 1'b1;
  initial begin
    #42 $display("n = %0d", n);
    $finish;
  end
endmodule
