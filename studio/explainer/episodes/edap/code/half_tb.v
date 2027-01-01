module tb;
  reg a, b; wire s, c;
  half dut(.a(a), .b(b), .s(s), .c(c));
  initial begin
    $dumpfile("dump.vcd"); $dumpvars(0, tb);
    for (int i = 0; i < 4; i++) begin
      {a, b} = i[1:0]; #10;
      $display("%b + %b = %b%b", a, b, c, s);
    end
    $finish;
  end
endmodule
