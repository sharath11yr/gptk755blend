# Vivado course: 18 parts, every tool of the program
Rule: always show how things connect (clock, memory, logic, pins). The music box of the FPGA course (fpga/f15_joined) is the project of parts 9 to 14: clocking wizard gives the clock, block memory keeps the song, logic reads it, a pin plays it, the ILA watches it, the processor starts it.
Only facts from the manuals (FACTS.md). Say clearly, when a tool is not in the free Basic edition.
| part | file | tools |
|---|---|---|
| 1-8 | v01 ... v08 | install, project, simulation, synthesis, pins, implementation, board, timing (written) |
| 9 | v09_ip | IP catalog, Clocking Wizard (clock), Block Memory Generator + .coe (memory), FIFO Generator, output products, out-of-context, .veo, IP status / upgrade, example design; connected as music box |
| 10 | v10_ila | ILA, VIO, trigger, probes file, hw_ila dashboard, what the free edition can do, JTAG-to-AXI, IBERT |
| 11 | v11_bd | IP Integrator: block design, processor, AXI, memory, clock and reset, address editor, validate, HDL wrapper, XSA |
| 12 | v12_vitis | Vitis: platform, hello over UART, the program in the block memory, processor + own logic, MIG for the DDR3 |
| 13 | v13_reports | DRC, methodology, utilization, power, clock networks, clock interaction, CDC, control sets, high fanout, congestion, design analysis, SSN, bus skew |
| 14 | v14_place | device view tools, floorplanning, Pblock, LOC, highlight, schematic, find, cross probing, noise, physical optimisation, ECO, incremental, checkpoints |
| 15 | v15_tcl | Tcl console, journal and log, non-project mode, batch, own commands, git, project to script, hooks |
| 16 | v16_own | package own IP, AXI wizard, language templates, linter, FSM and RAM templates, SystemVerilog, VHDL, HLS, DFX, XADC wizard and system monitor |
| 17 | v17_menus | every menu, every window, layouts, settings, shortcuts, run strategies, post-synthesis and post-timing simulation, SAIF power, waveform tricks, simulators from others |
| 18 | v18_end | the 15 most common errors, interview, the whole way in one picture |
