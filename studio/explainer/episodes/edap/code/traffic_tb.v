module tb;
  reg clk=0, rst=1, car=0; wire [2:0] main, side;
  int crash = 0;
  traffic dut(.clk(clk), .rst(rst), .car(car),
              .main(main), .side(side));
  always #5 clk = ~clk;
  always @(negedge clk) if (!rst)
    if (!main[2] && !side[2]) crash++;
  always @(main or side) if (!rst)
    $display("%4d  main %b  side %b", $time, main, side);
  initial begin
    $dumpfile("dump.vcd"); $dumpvars(0, tb);
    #12 rst = 0;
    #100 car = 1;
    #60  car = 0;
    #200 $display("both not red: %0d times", crash);
    $finish;
  end
endmodule
