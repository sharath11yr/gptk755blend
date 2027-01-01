module tb;
  reg clk=0, rst=1, d=0; wire hit; integer i, n=0, bad=0;
  reg [2:0] last=0; reg [39:0] bits = 40'b1010110100_1110101010_0011010110_1011001011;
  seq101 dut(clk, rst, d, hit);
  always #5 clk = ~clk;
  initial begin
    $dumpfile("dump.vcd"); $dumpvars(0, tb);
    @(negedge clk); rst = 0;
    for (i=39; i>=0; i=i-1) begin
      d = bits[i]; last = {last[1:0], d}; @(negedge clk);
      if (hit !== (last==3'b101)) bad = bad+1;
      if (hit) n = n+1;
    end
    $display("hits=%0d errors=%0d", n, bad); $finish;
  end
endmodule
