`timescale 1ns / 1ps
module blink #(parameter N = 27) (
  input  clk,
  output led
);
  reg [N-1:0] count = 0;

  always @(posedge clk)
    count <= count + 1;

  assign led = count[N-1];
endmodule
