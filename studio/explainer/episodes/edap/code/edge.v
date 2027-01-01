module edges(input clk, input sig,
             output rise, output fall);
  reg old;
  always @(posedge clk) old <= sig;
  assign rise =  sig & ~old;
  assign fall = ~sig &  old;
endmodule

module debounce #(parameter N = 4)
  (input clk, input rst, input btn, output reg ok);
  reg s1, s2;
  reg [$clog2(N)-1:0] c;
  always @(posedge clk) begin s1 <= btn; s2 <= s1; end
  always @(posedge clk)
    if (rst) begin c <= 0; ok <= 0; end
    else if (s2 == ok) c <= 0;
    else if (c == N-1) begin c <= 0; ok <= s2; end
    else c <= c + 1'b1;
endmodule
