module tb;
  reg [3:0] d; wire [6:0] s;
  seg7 dut(.d(d), .s(s));
  initial begin
    for (int i = 2; i < 5; i++) begin
      d = i[3:0]; #10;
      $display(" %s", s[0] ? "--" : "  ");
      $display("%s  %s", s[5] ? "|" : " ", s[1] ? "|" : " ");
      $display(" %s", s[6] ? "--" : "  ");
      $display("%s  %s", s[4] ? "|" : " ", s[2] ? "|" : " ");
      $display(" %s", s[3] ? "--" : "  ");
    end
    $finish;
  end
endmodule
