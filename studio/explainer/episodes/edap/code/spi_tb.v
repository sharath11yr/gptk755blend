module tb;
  reg clk=0, rst=1, start=0; reg [7:0] tx=8'hA5;
  wire [7:0] rx; wire cs, sck, mosi, miso;
  spi dut(.clk(clk), .rst(rst), .start(start), .tx(tx),
    .rx(rx), .cs(cs), .sck(sck), .mosi(mosi), .miso(miso));

  // a small pretend sensor: it answers with 3C
  reg [7:0] s = 8'h3C; reg [7:0] heard = 0;
  assign miso = s[7];
  always @(posedge sck) heard <= {heard[6:0], mosi};
  always @(negedge sck) if (!cs) s <= {s[6:0], 1'b0};

  always #5 clk = ~clk;
  initial begin
    $dumpfile("dump.vcd"); $dumpvars(0, tb);
    @(negedge clk); @(negedge clk) rst = 0;
    start = 1; @(negedge clk) start = 0;
    @(posedge cs); #10;
    $display("the sensor heard %h", heard);
    $display("we received      %h", rx);
    $finish;
  end
endmodule
