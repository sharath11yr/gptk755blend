module tb;
  reg clk=0, rst=1, start=0; reg [7:0] d=0;
  wire line, busy, valid; wire [7:0] got;
  int ok=0, bad=0;
  uart_tx t(.clk(clk), .rst(rst), .start(start),
            .data(d), .tx(line), .busy(busy));
  uart_rx r(.clk(clk), .rst(rst), .rx(line),
            .data(got), .valid(valid));
  always #5 clk = ~clk;
  always @(posedge clk) if (valid)
    if (got === d) ok++; else bad++;
  initial begin
    $dumpfile("dump.vcd"); $dumpvars(0, tb);
    repeat (4) @(negedge clk); rst = 0;
    repeat (4) @(negedge clk);
    for (int i = 0; i < 256; i++) begin
      d = 8'h41 + i[7:0]; start = 1;
      @(negedge clk) start = 0;
      wait (!busy); repeat (12) @(negedge clk);
    end
    $display("ok=%0d bad=%0d", ok, bad);
    $finish;
  end
endmodule
