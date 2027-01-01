module tb;
  typedef struct packed {
    logic [3:0] op;
    logic [3:0] num;
  } instr_t;
  instr_t i;
  int q[$];
  string name = "Asha";
  initial begin
    i = 8'h27;
    $display("op=%0d num=%0d", i.op, i.num);
    q.push_back(5); q.push_back(7); q.push_back(9);
    $display("first=%0d, still %0d in it", q.pop_front(), q.size());
    foreach (q[k]) $display("q[%0d]=%0d", k, q[k]);
    $display("Hello %s, %0d letters", name, name.len());
  end
endmodule
