module tb;
  reg [7:0] a, b, want; reg [2:0] op; wire [7:0] y; wire zero;
  int bad = 0, n = 0;
  alu dut(.a(a), .b(b), .op(op), .y(y), .zero(zero));

  task check(input [7:0] w);
    n++;
    if (y !== w) begin
      bad++;
      $display("WRONG op=%0d a=%0d b=%0d y=%0d want=%0d", op, a, b, y, w);
    end
  endtask

  initial begin
    $dumpfile("dump.vcd"); $dumpvars(0, tb);
    repeat (1000) begin
      a = $urandom; b = $urandom; op = $urandom_range(0, 5);
      case (op)
        0: want = a + b;   1: want = a - b;
        2: want = a & b;   3: want = a | b;
        4: want = a ^ b;   default: want = (a < b) ? 1 : 0;
      endcase
      #10 check(want);
    end
    $display("%0d tests, %0d wrong", n, bad);
    $finish;
  end
endmodule
