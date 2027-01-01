module blink #(parameter N = 4)
  (input clk, input rst, output reg led);
  reg [$clog2(N)-1:0] c;
  always @(posedge clk)
    if (rst) begin c <= 0; led <= 0; end
    else if (c == N-1) begin
      c <= 0;
      led <= ~led;
    end
    else c <= c + 1'b1;
endmodule
