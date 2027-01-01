module decoder(input [1:0] a, input en,
               output [3:0] y);
  assign y = en ? (4'b0001 << a) : 4'b0000;
endmodule

module prio(input [3:0] in,
            output reg [1:0] n, output any);
  assign any = |in;
  always @(*)
    if      (in[3]) n = 2'd3;
    else if (in[2]) n = 2'd2;
    else if (in[1]) n = 2'd1;
    else            n = 2'd0;
endmodule
