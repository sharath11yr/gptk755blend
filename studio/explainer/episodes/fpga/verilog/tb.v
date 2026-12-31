`timescale 1ns/1ps
module tb; reg clk=0; always #5 clk=~clk;
 reg st=0; wire tx,busy; reg [7:0] d=8'h48; uart_tx u(clk,st,d,tx,busy);
 integer i; reg [9:0] got; time t0;
 wire [2:0] car,walk; reg b=0; traffic #(.SEC(20)) tr(clk,b,car,walk); reg [1:0] ls; 
 always @(posedge clk) begin ls<=tr.state; if (ls!==tr.state) $display("%0t state %0d car %b walk %b", $time, tr.state, car, walk); end
 reg bb=0; wire ld; button bt(clk,bb,ld); always @(ld) $display("%0t button led %b",$time,ld);
 initial begin #1003 b=1; #40 b=0; end
 initial begin #100 repeat(3) begin bb=1; #20000 bb=0; #20000; end bb=1; t0=$time; @(posedge ld) $display("debounce took %0t",$time-t0); end
 initial begin #22 st=1; @(posedge clk); #1 st=0; @(negedge tx); t0=$time; #4340; for(i=0;i<10;i=i+1) begin got[i]=tx; #8680; end $display("uart %b char %c", got, got[8:1]); wait(!busy); $display("uart time %0t", $time-t0); #11000000 $finish; end
endmodule
