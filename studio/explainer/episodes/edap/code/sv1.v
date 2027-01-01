typedef enum logic [1:0] {IDLE, RUN, STOP} state_t;
module motor(input  logic clk, rst, go, halt,
             output state_t state, output logic on);
  always_ff @(posedge clk)
    if (rst) state <= IDLE;
    else case (state)
      IDLE: if (go)   state <= RUN;
      RUN:  if (halt) state <= STOP;
      STOP: state <= IDLE;
      default: state <= IDLE;
    endcase
  always_comb on = (state == RUN);
endmodule
