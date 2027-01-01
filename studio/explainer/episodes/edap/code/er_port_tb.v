module tb;
  reg [3:0] a, b; wire [4:0] s;
  adder dut(.a(a), .bb(b), .s(s));
  initial begin
    a = 7; b = 5; #10;
    $display("%0d + %0d = %0d", a, b, s);
    $finish;
  end
endmodule
