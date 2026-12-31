module ram (input clk, we, input [9:0] addr, input [7:0] din, output reg [7:0] dout);
  reg [7:0] mem [0:1023];
  always @(posedge clk) begin
    if (we) mem[addr] <= din;
    dout <= mem[addr];
  end
endmodule
module fifo8 (input clk, input in_valid, output in_ready, input [7:0] in_data, output out_valid, input out_ready, output [7:0] out_data);
  reg [7:0] mem [0:7]; reg [3:0] w = 0, r = 0;
  assign in_ready  = (w - r) != 4'd8;
  assign out_valid = w != r;
  assign out_data  = mem[r[2:0]];
  always @(posedge clk) begin
    if (in_valid && in_ready) begin mem[w[2:0]] <= in_data; w <= w + 1; end
    if (out_valid && out_ready) r <= r + 1;
  end
endmodule
module adv_tb; reg clk = 0; always #5 clk = ~clk; reg v = 0, rdy = 0; reg [7:0] d = 0, want = 0; wire ir, ov; wire [7:0] q; integer n = 0, bad = 0, full = 0, deep = 0, lvl = 0;
  fifo8 u (clk, v, ir, d, ov, rdy, q);
  reg we = 0; reg [9:0] a = 5; reg [7:0] di = 77; wire [7:0] dq; ram m (clk, we, a, di, dq);
  always @(posedge clk) begin if (v && ir) d <= d + 1; if (!ir) full = full + 1; if (ov && rdy) begin if (q !== want) bad = bad + 1; want <= want + 1; n = n + 1; end end
  always @(negedge clk) begin v = $random; rdy = ($random & 3) == 0; end
  initial begin #10000; $display("fifo: %0d words, %0d wrong, full %0d times", n, bad, full); @(negedge clk) we = 1; @(negedge clk) we = 0; @(negedge clk) $display("ram reads %0d", dq); $display("fixed: 1.5*2.25 = %0d/256", 24*36); $finish; end
endmodule
