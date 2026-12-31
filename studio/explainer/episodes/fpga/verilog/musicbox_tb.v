module t; reg c=0; always #10 c=~c; reg l=0,b=0; wire s; musicbox u(c,l,b,s); integer n=0; reg [7:0] a=0; time t0=0;
always @(posedge s) begin if(n<3) $display("up %0t ns, period %0t",$time,$time-t0); t0=$time; n=n+1; end
always @(u.addr) $display("addr %0d at %0t, edges %0d",u.addr,$time,n);
always @(u.s1,u.s2,u.play) if($time<30000) $display("s1 %b s2 %b play %b note %h %0t",u.s1,u.s2,u.play,u.note,$time);
initial begin #100 l=1; #100 b=1; #2000 b=0; wait(u.addr==4); #100 $finish; end endmodule
