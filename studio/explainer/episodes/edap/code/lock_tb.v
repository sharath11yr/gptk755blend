module tb;
  reg clk = 0, rst = 1, press = 0;
  reg [3:0] key = 0;
  wire open, alarm;
  integer c, bad = 0, n = 0;
  lock dut(clk, rst, press, key, open, alarm);
  always #5 clk = ~clk;
  task reset;
    begin @(negedge clk) rst = 1; @(negedge clk) rst = 0; end
  endtask
  task type4(input integer code);
    integer d;
    for (d = 1000; d > 0; d = d / 10) begin
      key = (code / d) % 10; press = 1;
      @(negedge clk);
    end
  endtask
  initial begin
    for (c = 0; c < 10000; c = c + 1) begin
      reset; type4(c); press = 0; n = n + 1;
      if (open !== (c == 2719)) begin
        bad = bad + 1; $display("WRONG at %04d", c);
      end
      if (open) $display("%04d opens the door", c);
    end
    reset; repeat (3) type4(1234); press = 0;
    $display("3 x wrong: alarm = %b", alarm);
    type4(2719); press = 0;
    $display("right code now: open = %b", open);
    $display("%0d codes, %0d wrong", n, bad);
    $finish;
  end
endmodule
