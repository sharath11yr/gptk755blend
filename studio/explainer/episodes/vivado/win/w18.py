"windows of part 18: the famous errors: the code above, the message below"
from win import *; from w1 import PM
from w4 import msgs, RD, CR, WN
from w9 import mb
W = {}
SH = ("IP Integrator", "Simulation", "RTL Analysis", "Synthesis", "Implementation")
def er(name, file, lines, msg, c=RD, kind="Errors", lang="v", first=1, mark=None):
    W[name] = mb(main(PM, sources(top="music (music.v)", sel=1) + props() + editor(file, lines, lang, first=first, mark=mark) + results(msgs([(c, msg)], [(kind, c, 1)]), on=1), short=SH))
er("x_mod", "music.v", ["  wire clk50, lock;", "  wire [7:0] addr;", "", "  playr logic1 (", "    .clk50(clk50), .btn(btn),", "    .addr(addr), .spk(spk));"], "[Synth 8-439] module 'playr' not found &nbsp; [music.v:15]", first=12)
er("x_net", "player.v", ["always @(posedge clk50)", "  if (btn) spk <= 0;", "", "always @(posedge clk50)", "  if (tick) spk <= ~spk;"], "[DRC MDRV-1] Multiple Driver Nets: Net spk has multiple drivers", first=20)
er("x_loop", "player.v", ["wire [7:0] n;", "", "assign n = n + 1;"], "[DRC LUTLP-1] Combinatorial Loop Alert: LUT cells form a combinatorial loop", first=20)
er("x_xdc", "arty.xdc", ["set_property PACKAGE_PIN E3  [get_ports clk]", "set_property PACKAGE_PIN D9  [get_ports btn]", "set_property PACKAGE_PIN G13 [get_ports speaker]"], "[Common 17-55] 'set_property' expects at least one object &nbsp; [arty.xdc:3]", CR, "Critical warnings", "x")
er("x_clk", "arty.xdc", ["# plug JA, pin 1: not a clock pin", "set_property PACKAGE_PIN G13 [get_ports clk]", "create_clock -period 10.000 [get_ports clk]"], "[Place 30-574] Poor placement for routing between an IO pin and BUFG", lang="x")
er("x_low", "music.v", ["module music (", "  input  clk,", "  input  btn,", "  output spk", ");"], "[Labtools 27-3165] End of startup status: LOW")
er("x_hub", "music.v", ["ila_0 eye (", "  .clk(clk50),", "  .probe0(addr),", "  .probe1(spk));"], "[Labtools 27-3123] The debug hub core was not detected", WN, "Warnings", first=30)
