class Packet;
  rand bit [7:0] addr;
  rand bit [7:0] data;
  constraint small { addr < 16; }
  constraint even  { data % 2 == 0; }
endclass

module tb;
  Packet p = new();
  initial
    repeat (4) begin
      if (!p.randomize()) $error("impossible!");
      $display("%0d -> drawer %0d", p.data, p.addr);
    end
endmodule
