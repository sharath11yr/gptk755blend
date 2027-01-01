module tb;
  logic [2:0] op;
  int hit[8];
  int seen = 0;
  initial begin
    for (int n = 1; n <= 20; n++) begin
      op = $urandom;
      if (hit[op] == 0) seen++;
      hit[op]++;
      if (n % 5 == 0)
        $display("after %0d tests: %0d of 8", n, seen);
    end
    foreach (hit[k])
      if (hit[k] == 0) $display("never tested: %0d", k);
  end
endmodule
