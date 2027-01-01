module tb;
  reg a, b; wire y;
  and2 dut(.a(a), .b(b), .y(y));
  initial begin
    $dumpfile("dump.vcd"); $dumpvars(0, tb);
    a=0; b=0; #10; $display("%b %b -> %b", a, b, y);
    a=0; b=1; #10; $display("%b %b -> %b", a, b, y);
    a=1; b=0; #10; $display("%b %b -> %b", a, b, y);
    a=1; b=1; #10; $display("%b %b -> %b", a, b, y);
    $finish;
  end
endmodule
