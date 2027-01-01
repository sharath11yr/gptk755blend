module lock(input clk, input rst,
            input press, input [3:0] key,
            output open, output alarm);
  reg [2:0] pos;      // how many keys so far
  reg       good;     // all right until now?
  reg [1:0] fails;
  wire [3:0] want = pos == 0 ? 4'd2 : pos == 1 ? 4'd7 :
                    pos == 2 ? 4'd1 : 4'd9;
  wire ok = good && key == want;
  always @(posedge clk)
    if (rst) begin
      pos <= 0; good <= 1; fails <= 0;
    end else if (press && !open && !alarm) begin
      if (pos == 3 && !ok) begin
        pos <= 0; good <= 1; fails <= fails + 1'b1;
      end else begin
        pos <= pos + 1'b1; good <= ok;
      end
    end
  assign open  = pos == 4;
  assign alarm = fails == 3;
endmodule
