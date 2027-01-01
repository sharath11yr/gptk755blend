module tb;
  parameter N = 3;
  int k = 1;
  initial begin
    if ($value$plusargs("k=%d", k)) $display("k from outside");
    if ($test$plusargs("loud")) $display("LOUD!");
`ifdef FAST
    $display("fast version");
`endif
    for (int i = 0; i < N; i++)
      $display("%0d x %0d = %0d", i, k, i * k);
    $finish;
  end
endmodule
