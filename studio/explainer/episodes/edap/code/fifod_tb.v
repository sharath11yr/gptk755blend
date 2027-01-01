module tb;
  reg clk=0, rst=1, wr=0, rd=0;
  reg [7:0] din=0; wire [7:0] dout;
  wire full, empty;
  fifo dut(.clk(clk), .rst(rst), .wr(wr), .rd(rd),
    .din(din), .dout(dout), .full(full), .empty(empty));
  always #5 clk = ~clk;
  initial begin
    $dumpfile("dump.vcd"); $dumpvars(0, tb);
    @(negedge clk) rst = 0;
    wr = 1;
    for (int i = 1; i <= 5; i++) begin
      din = i[7:0]; @(negedge clk);
    end
    wr = 0; rd = 1;
    repeat (5) @(negedge clk);
    $finish;
  end
endmodule
