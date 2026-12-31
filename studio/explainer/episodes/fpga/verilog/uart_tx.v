module uart_tx (input clk, input start, input [7:0] data, output reg tx = 1, output busy);
  reg [9:0] shift = 0;
  reg [9:0] tick = 0;
  reg [3:0] left = 0;
  assign busy = (left != 0);
  always @(posedge clk)
    if (!busy) begin
      if (start) begin
        shift <= {1'b1, data, 1'b0};
        left  <= 10;
        tick  <= 0;
      end
    end else begin
      tx <= shift[0];
      if (tick == 867) begin
        tick  <= 0;
        shift <= {1'b1, shift[9:1]};
        left  <= left - 1;
      end else
        tick <= tick + 1;
    end
endmodule
