module test;
  initial begin
    $display("Hello, chip!");
    #5;
    $display("It is now %0d", $time);
    #10;
    $display("It is now %0d", $time);
    $finish;
  end
endmodule
