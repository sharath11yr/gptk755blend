`include "uvm_macros.svh"
import uvm_pkg::*;

class hello extends uvm_test;
  `uvm_component_utils(hello)
  function new(string name, uvm_component parent);
    super.new(name, parent);
  endfunction
  task run_phase(uvm_phase phase);
    phase.raise_objection(this);
    `uvm_info("HI", "Hello UVM!", UVM_LOW)
    #100;
    phase.drop_objection(this);
  endtask
endclass

module tb;
  initial run_test("hello");
endmodule
