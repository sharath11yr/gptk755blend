module two(input clk, input d, output reg a, output reg b);
  always @(posedge clk) begin
    a <= d;
    b <= a;
  end
endmodule
