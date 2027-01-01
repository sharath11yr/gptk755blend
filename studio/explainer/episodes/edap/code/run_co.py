import sys
from cocotb_tools.runner import get_runner
r = get_runner("icarus")
r.build(sources=["design.sv"], hdl_toplevel="alu", build_args=["-g2012"], always=True)
r.test(hdl_toplevel="alu", test_module="testbench")
