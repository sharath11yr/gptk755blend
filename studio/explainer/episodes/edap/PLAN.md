# EDA Playground - full course plan (from zero, every button, real code)

Title: "EDA Playground Full Course ..." (never "3D"). Thumbnail in the KiCad look with a picture by the owner. Public upload after the VLSI roadmap, before Cadence.
Careful with words: the site is FREE, it is not itself open source. Some tools in it (Icarus, Verilator, Yosys) are open source, others are commercial and need a registered account.
Every code in the film is run first. Every screen is taken from the real site or redrawn from it. What cannot be confirmed stays out.

## Wish of the owner (1 January 2027): examples of everything (mux, decoder ...), all big projects, the tool explained so thoroughly that nobody needs another video. -> 40 parts
A. Start: 1 why  2 what happens at Run  3 log in  4 every button  5 hello  6 design and testbench
B. Building blocks: 7 AND and the signs  8 EPWave, every button  9 adders  10 mux and latch trap  11 decoder, encoder, priority, 7 segments  12 flip-flop  13 counter, blinker  14 shift register  15 edge detector and button debounce  16 memory: registers, RAM, ROM  17 state machine: sequence detector
C. Projects: 18 traffic light  19 ALU with a test that checks itself  20 FIFO  21 UART  22 SPI  23 PWM: breathing light  24 vending machine  25 digital clock  26 a small processor: plan and parts  27 the processor runs a program, clock by clock
D. Mistakes: 28 error messages one by one  29 x and z, endless runs, limits
E. The rest of the tool: 30 Yosys: see your gates  31 several files, run options, run.bash, download  32 VHDL with GHDL  33 SystemVerilog  34 classes and random tests  35 coverage and assertions  36 UVM (own pictures, not run)  37 save, share, find examples
F. End: 38 one design, the whole road  39 EDA Playground, Vivado or Cadence  40 interview questions, next steps

## RULES OF THE SITE (read on edaplayground.com/register, 1 January 2027) - must be kept
- A validated login must not be given to any other person: never use or ask for the login of the owner's college.
- Showing the use of the licensed products (Aldec Riviera-PRO, Cadence Xcelium and Specman, Siemens Questa and Precision, Synopsys VCS) in a public video is forbidden without the written permission of Doulos; also their speed and behaviour.
- So the film runs ONLY the open tools: Icarus Verilog 12.0, Verilator 5.044, Yosys 0.37, GHDL 5.1.1. The commercial names are only read from the menu.
- "Doulos does not endorse training material from other suppliers": say in the description that the course is independent.
- Results in the log are made by the same open tools on our own computer and put into a picture of the page: say so in the description.
## Confirmed on the site and its help pages
- Left = testbench (testbench.sv), right = design (design.sv), design is compiled first. Buttons: New, Run, Save, then Copy; menus Resources, Community, Help, Playgrounds, Log In.
- Left side: Languages & Libraries; Tools & Simulators (compile options -Wall -g2012 for Icarus, run options, run.bash, Open EPWave after run, show output text / SVG file, download files after run); Examples. Bottom: Log and Share.
- Typing works without login, Run needs a login. Google login: all non-commercial and some commercial simulators.
- Run: 60 seconds, 100 MB. Playground: 1,000,000 characters. EPWave: $dumpfile("dump.vcd"), $dumpvars, pop-ups allowed, Get Signals.
- + adds a file, double click renames, `include for more files; VHDL needs the top entity. Yosys reads only the design side; "Show diagram after run".
- Share: Private, Public (anyone with the link), Published (in the search). Deleted playgrounds: search deleted:true.
