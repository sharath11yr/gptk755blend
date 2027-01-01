module tb;
  reg clk=0, rst=1, wr=0, rd=0;
  reg [7:0] din=0; wire [7:0] dout;
  wire full, empty;
  reg [7:0] q [0:1023];
  integer h=0, t=0, i, bad=0, sawfull=0;
  fifo dut(.clk(clk), .rst(rst), .wr(wr), .rd(rd),
    .din(din), .dout(dout), .full(full), .empty(empty));
  always #5 clk = ~clk;
  initial begin
    $dumpfile("dump.vcd"); $dumpvars(0, tb);
    @(negedge clk); rst = 0;
    for (i=0; i<500; i=i+1) begin
      wr = $random; rd = $random; din = $random; #1;
      if (empty !== (h==t) || full !== (t-h==4)) bad=bad+1;
      if (!empty && dout !== q[h]) bad = bad+1;
      if (full) sawfull = sawfull+1;
      if (wr && !full) begin q[t] = din; t = t+1; end
      if (rd && !empty) h = h+1;
      @(negedge clk);
    end
    $display("written=%0d read=%0d full=%0d errors=%0d",
             t, h, sawfull, bad);
    $finish;
  end
endmodule
