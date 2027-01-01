module cpu(input clk, input rst,
           output reg [7:0] out, output reg show,
           output reg halt);
  localparam LDI=1, LD=2, ST=3, ADD=4, SUB=5,
             JMP=6, JNC=7, OUT=8, HLT=15;
  reg [7:0] rom [0:15];  reg [7:0] ram [0:15];
  reg [3:0] pc;  reg [7:0] ir, a;  reg carry, run;
  wire [3:0] op = ir[7:4], n = ir[3:0];
  initial $readmemh("prog.hex", rom);

  always @(posedge clk) begin
    show <= 0;
    if (rst) begin pc<=0; a<=0; carry<=0; run<=0; halt<=0; end
    else if (!halt) begin
      run <= ~run;
      if (!run) begin            // step 1: fetch
        ir <= rom[pc];  pc <= pc + 1'b1;
      end
      else case (op)             // step 2: execute
        LDI: a <= {4'd0, n};
        LD:  a <= ram[n];
        ST:  ram[n] <= a;
        ADD: {carry, a} <= a + ram[n];
        SUB: {carry, a} <= a - ram[n];
        JMP: pc <= n;
        JNC: if (!carry) pc <= n;
        OUT: begin out <= a; show <= 1; end
        HLT: halt <= 1;
        default: ;
      endcase
    end
  end
endmodule
