module tb;
  reg clk=0, rst=1; wire [23:0] t;
  int bad = 0, want;
  clock dut(.clk(clk), .rst(rst), .tick(1'b1), .t(t));
  always #5 clk = ~clk;
  initial begin
    $dumpfile("dump.vcd"); $dumpvars(1, tb);
    @(negedge clk) rst = 0;
    for (int s = 1; s <= 86400; s++) begin
      @(negedge clk);
      want = s % 86400;
      if (t !== {4'(want/36000), 4'(want/3600%10),
                 4'(want/600%6), 4'(want/60%10),
                 4'(want/10%6),  4'(want%10)}) bad++;
      if (s==59 || s==60 || s==3600 || s==86399 || s==86400)
        $display("%6d s  ->  %h:%h:%h", s, t[23:16], t[15:8], t[7:0]);
    end
    $display("a whole day tested, wrong seconds: %0d", bad);
    $finish;
  end
endmodule
