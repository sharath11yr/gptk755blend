module pwm(input clk, input rst, input [3:0] duty,
           output out);
  reg [3:0] c;
  always @(posedge clk)
    if (rst) c <= 0;
    else     c <= c + 1'b1;
  assign out = (c < duty);
endmodule

module breathe #(parameter SLOW = 16)
  (input clk, input rst, output reg [3:0] duty);
  reg [$clog2(SLOW)-1:0] t; reg down;
  always @(posedge clk)
    if (rst) begin t <= 0; duty <= 0; down <= 0; end
    else if (t != SLOW-1) t <= t + 1'b1;
    else begin
      t <= 0;
      if (!down && duty == 15) down <= 1;
      else if (down && duty == 0) down <= 0;
      else duty <= down ? duty - 1'b1 : duty + 1'b1;
    end
endmodule
