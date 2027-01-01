module keep(input en, input d, output reg y);
  always @(*)
    if (en) y = d;
endmodule
