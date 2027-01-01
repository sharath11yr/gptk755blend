module xz(input clk, input a, input b,
          output y, output z, output reg [3:0] n);
  assign y = a;
  assign y = b;              // two drivers!
  // z: nobody drives it
  always @(posedge clk)
    n <= n + 1'b1;           // no reset!
endmodule
