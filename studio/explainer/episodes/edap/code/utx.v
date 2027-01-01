module uart_tx #(parameter DIV = 8)
  (input clk, input rst, input start,
   input [7:0] data, output reg tx, output busy);
  reg [9:0] sh;
  reg [3:0] left;
  reg [$clog2(DIV)-1:0] c;
  assign busy = (left != 0);
  always @(posedge clk)
    if (rst) begin
      tx <= 1; left <= 0; c <= 0;
    end
    else if (!busy) begin
      tx <= 1;
      if (start) begin
        sh <= {1'b1, data, 1'b0};
        left <= 10; c <= 0;
      end
    end
    else begin
      tx <= sh[0];
      if (c == DIV-1) begin
        c <= 0;
        sh <= {1'b1, sh[9:1]};
        left <= left - 1'b1;
      end
      else c <= c + 1'b1;
    end
endmodule
