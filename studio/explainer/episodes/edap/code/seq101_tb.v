module tb;
  reg clk = 0, rst = 1, d = 0; wire hit;
  reg [9:0] msg = 10'b0101011010;
  int hits = 0;
  seq101 dut(.clk(clk), .rst(rst), .d(d), .hit(hit));
  always #5 clk = ~clk;
  initial begin
    $dumpfile("dump.vcd"); $dumpvars(0, tb);
    @(negedge clk) rst = 0;
    for (int i = 9; i >= 0; i--) begin
      d = msg[i];
      @(negedge clk) if (hit) hits++;
      $display("bit %b  state %0d  hit %b", d, dut.s, hit);
    end
    $display("hits = %0d", hits);
    $finish;
  end
endmodule
