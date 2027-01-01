module tb;
  reg ready = 0;
  integer n = 0;
  initial begin
    while (!ready) n = n + 1;
    $display("ready!");
  end
  initial #100 ready = 1;
endmodule
