module tb;
  logic clk = 0, req = 0, ack = 0;
  always #5 clk = ~clk;
  // after req, ack must come one clock later
  assert property (@(posedge clk) req |=> ack)
    else $display("%0t: no answer!", $time);
  initial begin
    @(negedge clk) req = 1;
    @(negedge clk) req = 0; ack = 1;
    @(negedge clk) ack = 0;
    @(negedge clk) req = 1;
    @(negedge clk) req = 0;
    repeat (2) @(negedge clk);
    $finish;
  end
endmodule
