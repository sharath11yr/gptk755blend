module tb;
  reg clk=0, rst=1, start=0; reg [7:0] d=0; wire line, busy, valid; wire [7:0] got; integer i, ok=0, bad=0;
  uart_tx t(clk, rst, start, d, line, busy); uart_rx r(clk, rst, line, got, valid);
  always #5 clk = ~clk;
  always @(posedge clk) if (valid) if (got === d) ok = ok+1; else bad = bad+1;
  initial begin
    $dumpfile("dump.vcd"); $dumpvars(0, tb);
    repeat (4) @(negedge clk); rst = 0; repeat (4) @(negedge clk);
    for (i=0; i<256; i=i+1) begin d = i; start = 1; @(negedge clk); start = 0; wait (!busy); repeat (12) @(negedge clk); end
    $display("ok=%0d bad=%0d", ok, bad); $finish;
  end
endmodule
