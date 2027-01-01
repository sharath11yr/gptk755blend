module tb;
  reg clk=0, rst=1, btn=0; wire ok, rise, fall;
  int presses = 0;
  debounce b(.clk(clk), .rst(rst), .btn(btn), .ok(ok));
  edges    e(.clk(clk), .sig(ok), .rise(rise), .fall(fall));
  always #5 clk = ~clk;
  always @(posedge clk) if (rise) presses++;
  initial begin
    $dumpfile("dump.vcd"); $dumpvars(0, tb);
    #12 rst = 0;
    #10 btn = 1; #8 btn = 0; #6 btn = 1; #9 btn = 0;
    #7  btn = 1; #120;
    btn = 0; #9 btn = 1; #7 btn = 0; #120;
    $display("the finger pressed once, counted: %0d", presses);
    $finish;
  end
endmodule
