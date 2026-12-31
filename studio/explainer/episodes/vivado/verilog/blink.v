module blink (input clk, output led);
  reg [26:0] count = 0;
  always @(posedge clk)
    count <= count + 1;
  assign led = count[26];
endmodule
