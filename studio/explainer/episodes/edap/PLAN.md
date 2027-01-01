# EDA Playground - full course plan (from zero, every button, real code)

Title: "EDA Playground Full Course ..." (never "3D"). Thumbnail in the KiCad look with a picture by the owner. Public upload after the VLSI roadmap, before Cadence.
Careful with words: the site is FREE, it is not itself open source. Some tools in it (Icarus, Verilator, Yosys) are open source, others are commercial and need a registered account.
Every code in the film is run first. Every screen is taken from the real site or redrawn from it. What cannot be confirmed stays out.

## A. Start
1. Why: a chip laboratory in the browser (no installation, also on a weak laptop)
2. What happens when you press Run: browser, server, compiler, simulator, log, waves
3. Log in: Google account or full account, and what each one opens
4. The whole page, button by button
5. First run: "Hello, chip"
6. Design and testbench: the two windows, and why there are two
## B. Verilog by doing (each: circuit in pictures, code, test, run, waves, clock by clock)
7. AND gate   8. EPWave: every button   9. Half and full adder   10. Multiplexer, and the latch trap
11. Flip-flop: blocking and non-blocking   12. Counter and blinker   13. Shift register
14. State machine: sequence detector   15. Small ALU with a test that checks itself   16. FIFO   17. UART transmitter and receiver
## C. Reading mistakes
18. Error messages, one by one (compile, elaboration, run)   19. x and z, endless runs, limits (60 s, 100 MB)
## D. More tools and languages
20. Synthesis with Yosys: see your gates   21. Several files, run options, download   22. VHDL, and the top entity
23. SystemVerilog: logic, interface, always_ff   24. Classes and random tests   25. Coverage and assertions (only what the open tools can run is shown running)
26. UVM: every box explained with our own pictures and code; NOT shown running in a commercial simulator   27. Save, share: private, public, published
## E. End
28. Project: the whole road with one design   29. EDA Playground, Vivado or Cadence: when which?   30. Interview questions, next steps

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
