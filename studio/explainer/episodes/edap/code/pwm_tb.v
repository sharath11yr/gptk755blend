module tb;
  reg clk=0, rst=1; wire [3:0] duty; wire led;
  int on = 0;
  breathe b(.clk(clk), .rst(rst), .duty(duty));
  pwm     p(.clk(clk), .rst(rst), .duty(duty), .out(led));
  always #5 clk = ~clk;
  always @(negedge clk) if (!rst && led) on++;
  always @(duty) if (!rst) begin
    $display("duty %2d: light on for %0d of 16", duty - 1, on);
    on = 0;
  end
  initial begin
    $dumpfile("dump.vcd"); $dumpvars(0, tb);
    #12 rst = 0;
    #1300 $finish;
  end
endmodule
