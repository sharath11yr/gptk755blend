#!/bin/bash
yosys -q -p "read_verilog -sv design.sv; synth -top lock; write_verilog -noattr gates.v"
echo "gates.v: $(wc -l < gates.v) lines"
iverilog -g2012 gates.v testbench.sv
vvp a.out
