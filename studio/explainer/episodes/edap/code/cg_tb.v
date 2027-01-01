module tb;
  logic clk = 0;
  logic [2:0] op;
  always #5 clk = ~clk;

  covergroup cg @(posedge clk);
    coverpoint op {
      bins add   = {0};
      bins sub   = {1};
      bins logic_ops[] = {[2:4]};
      illegal_bins no  = {7};
    }
  endgroup
  cg c = new();

  initial begin
    repeat (20) @(negedge clk) op = $urandom_range(0, 6);
    $display("covered: %0.1f %%", c.get_coverage());
    $finish;
  end
endmodule
