module gate2 (input a, b, output y); assign y = a & b; endmodule
module vote (input a, b, c, output y); assign y = (a&b)|(b&c)|(a&c); endmodule
module add8 (input [7:0] a, b, output [8:0] s); assign s = a + b; endmodule
module mux16 (input [15:0] d, input [3:0] s, output y); assign y = d[s]; endmodule
module latch_trap (input en, d, output reg q); always @* if (en) q = d; endmodule
module mul (input clk, input signed [17:0] a, input signed [24:0] b, output reg signed [47:0] p); always @(posedge clk) p <= a*b; endmodule
module rom (input clk, input [9:0] a, output reg [35:0] q); reg [35:0] m[0:1023]; integer i; initial for(i=0;i<1024;i=i+1) m[i]=i*7; always @(posedge clk) q<=m[a]; endmodule
module ram64 (input clk, we, input [5:0] a, input d, output q); reg m[0:63]; always @(posedge clk) if(we) m[a]<=d; assign q=m[a]; endmodule
module sr32 (input clk, d, output q); reg [31:0] s; always @(posedge clk) s<={s[30:0],d}; assign q=s[31]; endmodule
module xor6 (input [5:0] a, output y); assign y=^a; endmodule
module and12 (input [11:0] a, output y); assign y=&a; endmodule
