module tb;
  reg clk = 0, ready = 0;
  always #5 clk = ~clk;
  initial begin
    wait (ready);
    $display("ready!");
    $finish;
  end
  initial begin
    #1000 $display("TIMEOUT: ready never came");
    $finish;
  end
endmodule
