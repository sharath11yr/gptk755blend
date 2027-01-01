# EDA Playground - full course plan (from zero, every button, real code)

Title: "EDA Playground Full Course ..." (never "3D"). Thumbnail in the KiCad look with a picture by the owner. Public upload after the VLSI roadmap, before Cadence.
Careful with words: the site is FREE, it is not itself open source. Some tools in it (Icarus, Verilator, Yosys) are open source, others are commercial and need a registered account.
Every code in the film is run first. Every screen is taken from the real site or redrawn from it. What cannot be confirmed stays out.

## Wish of the owner (1 January 2027): examples of everything (mux, decoder ...), all big projects, the tool explained so thoroughly that nobody needs another video. -> 48 parts
A. Start: 1 why  2 what happens at Run  3 log in  4 every button  5 hello  6 design and testbench
B. Building blocks: 7 AND and the signs  8 EPWave, every button  9 adders  10 mux and latch trap  11 decoder, encoder, priority, 7 segments  12 flip-flop  13 counter, blinker  14 shift register  15 edge detector and button debounce  16 memory: registers, RAM, ROM  17 state machine: sequence detector
C. Projects: 18 traffic light  19 ALU with a test that checks itself  20 FIFO  21 UART  22 SPI  23 PWM: breathing light  24 vending machine  25 digital clock  26 a small processor: plan and parts  27 the processor runs a program, clock by clock
D. Mistakes: 28 error messages one by one  29 x and z, endless runs, limits
E. EVERY tool, in detail (owner's wish: "explore them all the tools detailed"): 30 the map: 17 tools, 9 languages, which one when  31 Icarus: every option  32 Verilator: the strict one  33 Yosys 1: see your gates  34 Yosys 2: cell library, memory, FSM options; VTR  35 VHDL with GHDL  36 the commercial simulators and Precision: what each is for (public facts only, never shown running)  37 several files, run options, run.bash, download, the two old simulators (Cver, VeriWell)  38 SystemVerilog  39 classes and random tests  40 coverage and assertions  41 UVM / OVM (own pictures)  42 the libraries: OVL, SVUnit, SVAUnit, ClueLib, svlib, OSVVM, UVVM, VUnit, Easier UVM  43 Python: cocotb tests  44 C++ and SystemC, Specman e, TL-Verilog, Perl, Csh  45 save, share, find examples
F. End: 46 one design, the whole road  47 EDA Playground, Vivado or Cadence  48 interview questions, next steps

## Menus read from the site's own page (1 January 2027)
Languages: SystemVerilog/Verilog, VHDL, Specman e + SV/Verilog, Python + SV/Verilog, Python + VHDL, Python only, C++/SystemC, Perl, Csh
UVM/OVM: UVM 1.2, UVM IEEE 1800.2-2017, UVM 1.1d, OVM 2.1.2. Other: OVL, SVUnit, SVAUnit 3.0, ClueLib 0.6.1, svlib 0.5. VHDL: OVL, OSVVM, UVVM. SystemC 2.3.3. Boxes: TL-Verilog, Easier UVM, VUnit
Tools: Aldec Riviera Pro 2025.04, Cadence Xcelium 25.03, Siemens Questa 2025.2, Synopsys VCS 2025.06, Siemens Precision 2024.2, GHDL 5.1.1, Verilator v5.044, Icarus Verilog 12.0, Yosys 0.37, C++, Perl, Python, Csh, VTR 7.0, GPL Cver 2.12.a, VeriWell 2.8.7 (the page source has all of them; which ones are shown depends on the language)
Yosys boxes: use ABC with cell library, memory -nomap, fsm -nomap, skip FSM step. Verilator default: --build --trace-vcd --quiet-build -Wno-fatal --timescale 1ns/1ns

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

## State (1 January 2027)
- All 48 parts written, pictures of every scene looked at, every shown result made with the real tools. 237 minutes. The spoken text is frozen from now on (voices are made).
