module fifo #(parameter W = 8, A = 2)
  (input clk, input rst, input wr, input rd,
   input [W-1:0] din, output [W-1:0] dout,
   output full, output empty);
  reg [W-1:0] mem [0:(1<<A)-1];
  reg [A:0] wp, rp;
  assign empty = (wp == rp);
  assign full  = (wp[A] != rp[A]) &&
                 (wp[A-1:0] == rp[A-1:0]);
  assign dout  = mem[rp[A-1:0]];
  always @(posedge clk)
    if (rst) begin
      wp <= 0; rp <= 0;
    end
    else begin
      if (wr && !full) begin
        mem[wp[A-1:0]] <= din;
        wp <= wp + 1'b1;
      end
      if (rd && !empty) rp <= rp + 1'b1;
    end
endmodule
