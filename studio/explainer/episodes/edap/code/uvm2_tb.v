class item extends uvm_sequence_item;
  rand bit [7:0] a, b;
  rand bit [2:0] op;
  `uvm_object_utils(item)
  function new(string name = "item");
    super.new(name);
  endfunction
endclass

class driver extends uvm_driver #(item);
  `uvm_component_utils(driver)
  virtual alu_if vif;
  function new(string name, uvm_component parent);
    super.new(name, parent);
  endfunction
  task run_phase(uvm_phase phase);
    forever begin
      seq_item_port.get_next_item(req);
      vif.a <= req.a; vif.b <= req.b; vif.op <= req.op;
      @(posedge vif.clk);
      seq_item_port.item_done();
    end
  endtask
endclass
