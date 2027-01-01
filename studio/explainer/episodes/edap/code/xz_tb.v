module tb;
  reg clk = 0, a = 1, b = 0;
  wire y, z; wire [3:0] n;
  xz dut(.clk(clk), .a(a), .b(b), .y(y), .z(z), .n(n));
  always #5 clk = ~clk;
  initial begin
    $dumpfile("dump.vcd"); $dumpvars(0, tb);
    #20 $display("y=%b  z=%b  n=%b", y, z, n);
    b = 1;
    #20 $display("y=%b  z=%b  n=%b", y, z, n);
    if (n == 4'd4) $display("four"); else $display("not four");
    if (n === 4'bxxxx) $display("n is unknown");
    $finish;
  end
endmodule
