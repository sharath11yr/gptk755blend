#!/bin/bash
for w in 4 8 16; do
  echo "\`define W $w" > defs.vh
  iverilog -Wall -g2012 design.sv testbench.sv
  vvp a.out | grep bits
done
