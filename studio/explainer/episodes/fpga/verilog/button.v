module button (input clk, input btn, output reg led = 0);
  reg s1 = 0, s2 = 0, state = 0;
  reg [19:0] quiet = 0;
  always @(posedge clk) begin
    s1 <= btn;
    s2 <= s1;
    if (s2 == state)
      quiet <= 0;
    else
      quiet <= quiet + 1;
    if (&quiet) begin
      state <= s2;
      if (s2) led <= ~led;
    end
  end
endmodule
