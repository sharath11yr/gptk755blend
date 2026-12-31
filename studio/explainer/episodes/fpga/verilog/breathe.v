module breathe (input clk, output led);
  reg [15:0] fast = 0;
  reg [25:0] slow = 0;
  always @(posedge clk) begin
    fast <= fast + 1;
    slow <= slow + 1;
  end
  wire [7:0] level = slow[25] ? ~slow[24:17] : slow[24:17];
  assign led = (fast[15:8] < level);
endmodule
