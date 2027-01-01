module tb;
  reg [1:0] a; reg en; wire [3:0] y;
  reg [3:0] in; wire [1:0] n; wire any;
  decoder d(.a(a), .en(en), .y(y));
  prio    p(.in(in), .n(n), .any(any));
  initial begin
    $dumpfile("dump.vcd"); $dumpvars(0, tb);
    en = 1; in = 0;
    for (int i = 0; i < 4; i++) begin
      a = i[1:0]; #10 $display("a=%0d  y=%b", a, y);
    end
    en = 0; #10 $display("en=0 y=%b", y);
    in = 4'b0110; #10 $display("in=%b n=%0d any=%b", in, n, any);
    in = 4'b1001; #10 $display("in=%b n=%0d any=%b", in, n, any);
    in = 4'b0000; #10 $display("in=%b n=%0d any=%b", in, n, any);
    $finish;
  end
endmodule
