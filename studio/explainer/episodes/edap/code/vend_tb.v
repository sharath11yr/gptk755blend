module tb;
  reg clk=0, rst=1, cancel=0; reg [1:0] coin=0;
  wire tea; wire [5:0] back;
  int in=0, out=0, teas=0;
  vend dut(.clk(clk), .rst(rst), .coin(coin),
           .cancel(cancel), .tea(tea), .back(back));
  always #5 clk = ~clk;
  always @(negedge clk) begin
    if (tea) teas++;
    out += back;
  end
  task put(input [1:0] c, input int value);
    coin = c; in += value; @(negedge clk) coin = 0;
    if (tea) $display("  tea! back %0d", back);
    else     $display("  %0d in, sum %0d", value, dut.sum);
  endtask
  initial begin
    $dumpfile("dump.vcd"); $dumpvars(0, tb);
    @(negedge clk) rst = 0;
    put(2,10); put(1,5); put(2,10);
    put(3,20);
    put(1,5); put(2,10);
    cancel = 1; @(negedge clk) cancel = 0;
    $display("  cancel: back %0d", back);
    repeat (1000) begin
      int k; k = $urandom_range(1, 3);
      coin = k[1:0]; in += (k==1) ? 5 : (k==2) ? 10 : 20;
      @(negedge clk) coin = 0;
    end
    cancel = 1; @(negedge clk) cancel = 0; @(negedge clk);
    $display("money in %0d, teas %0d, back %0d", in, teas, out);
    $display("in - 20*teas - back = %0d", in - 20*teas - out);
    $finish;
  end
endmodule
