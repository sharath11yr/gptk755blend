module tb;
  reg clk = 0, rst = 1, si = 0; wire [3:0] q;
  reg [3:0] send = 4'b1011;
  shift dut(.clk(clk), .rst(rst), .si(si), .q(q));
  always #5 clk = ~clk;
  initial begin
    $dumpfile("dump.vcd"); $dumpvars(0, tb);
    @(negedge clk) rst = 0;
    for (int i = 3; i >= 0; i--) begin
      si = send[i];
      @(negedge clk) $display("sent %b  q = %b", si, q);
    end
    $finish;
  end
endmodule
