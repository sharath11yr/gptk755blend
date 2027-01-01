module tb;
  reg en, d; wire y;
  keep dut(.en(en), .d(d), .y(y));
  initial begin
    $dumpfile("dump.vcd"); $dumpvars(0, tb);
    en=1; d=1; #10; $display("en=%b d=%b y=%b", en, d, y);
    en=0; d=1; #10; $display("en=%b d=%b y=%b", en, d, y);
    en=0; d=0; #10; $display("en=%b d=%b y=%b", en, d, y);
    en=1; d=0; #10; $display("en=%b d=%b y=%b", en, d, y);
    $finish;
  end
endmodule
