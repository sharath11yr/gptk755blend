class Packet;
  logic [7:0] addr, data;
  function new();
    addr = $urandom_range(0, 15);
    data = $urandom;
  endfunction
  function void show(string who);
    $display("%s: write %0d to drawer %0d", who, data, addr);
  endfunction
endclass

module tb;
  Packet p;
  initial
    for (int k = 0; k < 4; k++) begin
      p = new();
      p.show("packet");
    end
endmodule
