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

module uart_rx #(parameter DIV = 8)
  (input clk, input rst, input rx,
   output reg [7:0] data, output reg valid);
  reg [3:0] n;
  reg [$clog2(DIV)-1:0] c;
  reg on, r1, r2;
  always @(posedge clk) begin r1 <= rx; r2 <= r1; end
  always @(posedge clk)
    if (rst) begin
      on <= 0; valid <= 0; n <= 0; c <= 0;
    end
    else begin
      valid <= 0;
      if (!on) begin
        if (!r2) begin on <= 1; c <= DIV/2-1; n <= 0; end
      end
      else if (c != 0) c <= c - 1'b1;
      else begin
        c <= DIV-1; n <= n + 1'b1;
        if (n == 0) begin if (r2) on <= 0; end
        else if (n <= 8) data <= {r2, data[7:1]};
        else begin on <= 0; valid <= r2; end
      end
    end
endmodule
