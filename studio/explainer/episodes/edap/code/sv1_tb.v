module tb;
  logic clk = 0, rst = 1, go = 0, halt = 0, on;
  state_t state, now;
  motor dut(.*);
  always #5 clk = ~clk;
  always @(state) begin
    now = state;
    $display("%0t %s", $time, now.name());
  end
  initial begin
    #12 rst = 0; go = 1;
    #20 go = 0; halt = 1;
    #30 $finish;
  end
endmodule
