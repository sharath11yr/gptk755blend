// tea costs 20. coins: 5, 10, 20
module vend(input clk, input rst,
            input [1:0] coin, input cancel,
            output reg tea, output reg [5:0] back);
  reg [5:0] sum;
  reg [5:0] v;
  always @(*)
    case (coin)
      2'd1: v = 5;
      2'd2: v = 10;
      2'd3: v = 20;
      default: v = 0;
    endcase
  always @(posedge clk) begin
    tea <= 0; back <= 0;
    if (rst) sum <= 0;
    else if (cancel) begin back <= sum; sum <= 0; end
    else if (sum + v >= 20) begin
      tea <= 1; back <= sum + v - 6'd20; sum <= 0;
    end
    else sum <= sum + v;
  end
endmodule
