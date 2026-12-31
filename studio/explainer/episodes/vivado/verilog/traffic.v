module traffic #(parameter SEC = 100_000_000) (input clk, input btn, output reg [2:0] car, output reg [2:0] walk);
  localparam GO = 0, SLOW = 1, STOP = 2, READY = 3;
  reg [1:0] state = GO;
  reg [29:0] t = 0;
  reg s1 = 0, s2 = 0, want = 0;
  always @(posedge clk) begin
    s1 <= btn; s2 <= s1;
    if (s2) want <= 1;
    t <= t + 1;
    case (state)
      GO:    if (want && t >= 5*SEC) begin state <= SLOW;  t <= 0; end
      SLOW:  if (t == 2*SEC)         begin state <= STOP;  t <= 0; end
      STOP:  if (t == 5*SEC)         begin state <= READY; t <= 0; want <= 0; end
      READY: if (t == 1*SEC)         begin state <= GO;    t <= 0; end
    endcase
    if (state == GO && t >= 5*SEC) t <= want ? 0 : t;
  end
  always @* case (state)
    GO:    begin car = 3'b010; walk = 3'b100; end
    SLOW:  begin car = 3'b110; walk = 3'b100; end
    STOP:  begin car = 3'b100; walk = 3'b010; end
    READY: begin car = 3'b110; walk = 3'b100; end
  endcase
endmodule
