module tb;
  reg [3:0] a, b; wire [4:0] sum;
  int bad = 0;
  add4 dut(.a(a), .b(b), .sum(sum));
  initial begin
    $dumpfile("dump.vcd"); $dumpvars(0, tb);
    for (int i = 0; i < 256; i++) begin
      {a, b} = i[7:0]; #10;
      if (sum != a + b) bad++;
    end
    a = 7; b = 5; #10;
    $display("%0d + %0d = %0d", a, b, sum);
    $display("256 sums tested, wrong: %0d", bad);
    $finish;
  end
endmodule
