module tb;
  reg [3:0] in; reg [1:0] sel; wire y;
  mux4 dut(.in(in), .sel(sel), .y(y));
  initial begin
    $dumpfile("dump.vcd"); $dumpvars(0, tb);
    in = 4'b0110;
    for (int i = 0; i < 4; i++) begin
      sel = i[1:0]; #10;
      $display("sel=%0d  y=%b", sel, y);
    end
    $finish;
  end
endmodule
