module traffic #(parameter G = 6, Y = 2)
  (input clk, input rst, input car,
   output reg [2:0] main, output reg [2:0] side);
  localparam MG=0, MY=1, SG=2, SY=3;
  reg [1:0] s; reg [3:0] t;
  always @(posedge clk)
    if (rst) begin s <= MG; t <= 0; end
    else begin
      t <= t + 1'b1;
      case (s)
        MG: if (car && t >= G-1) begin s <= MY; t <= 0; end
        MY: if (t == Y-1)        begin s <= SG; t <= 0; end
        SG: if (t == G-1)        begin s <= SY; t <= 0; end
        SY: if (t == Y-1)        begin s <= MG; t <= 0; end
      endcase
      if (s == MG && !car && t == 15) t <= 15;
    end
  always @(*) begin            // red yellow green
    main = 3'b100; side = 3'b100;
    case (s)
      MG: main = 3'b001;
      MY: main = 3'b010;
      SG: side = 3'b001;
      SY: side = 3'b010;
    endcase
  end
endmodule
