// SPI mode 0, highest bit first
module spi #(parameter DIV = 2)
  (input clk, input rst, input start,
   input [7:0] tx, output [7:0] rx,
   output reg cs, output reg sck,
   output mosi, input miso);
  reg [7:0] sh; reg got;
  reg [3:0] n; reg [7:0] c;
  assign mosi = sh[7];
  assign rx   = sh;
  always @(posedge clk)
    if (rst) begin
      cs <= 1; sck <= 0; n <= 0; c <= 0; sh <= 0; got <= 0;
    end
    else if (cs) begin
      if (start) begin cs <= 0; sh <= tx; n <= 0; c <= 0; end
    end
    else if (c != DIV-1) c <= c + 1'b1;
    else begin
      c <= 0;
      if (n == 8) cs <= 1;
      else if (!sck) begin sck <= 1; got <= miso; end
      else begin
        sck <= 0; sh <= {sh[6:0], got}; n <= n + 1'b1;
      end
    end
endmodule
