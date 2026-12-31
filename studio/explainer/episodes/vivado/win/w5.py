"windows of part 5: pins and constraints"
from win import *; from w1 import cb, rd, PM, summ, addbox
from w4 import NS, SYB, subs_, S1, N2, BN, msgs, RD, CR, WN, IN, row, base
from w3 import sm
W = {}
RN = "ABCDEFGHJKLMNPRTUV"
def package(use={}):
    s = "<rect x=208 y=18 width=524 height=524 rx=6 fill='#20262e' stroke='#0c0f13' stroke-width=3 /><circle cx=226 cy=36 r=7 fill='#cfd6de'/>"
    for r in range(18):
        s += f"<text x=192 y={56 + r * 27} text-anchor=middle font-size=15 fill='#333'>{RN[r]}</text>"
        for c in range(18):
            k = f"{RN[r]}{c + 1}"; u = use.get(k); s += f"<circle cx={240 + c * 27} cy={50 + r * 27} r={11 if u else 8.5} fill='{u[1] if u else '#d9a441'}' stroke='{'#fff' if u else '#8a6420'}' stroke-width={2.4 if u else 1} />"
            if u: s += f"<rect x={240 + c * 27 - 36} y={50 + r * 27 - 34} width=72 height=22 rx=4 fill='#20262e'/><text x={240 + c * 27} y={50 + r * 27 - 16} text-anchor=middle font-size=17 font-weight=700 fill='#fff'>{k} {u[0]}</text>"
    for c in range(18): s += f"<text x={240 + c * 27} y=12 text-anchor=middle font-size=14 fill='#333'>{c + 1}</text>"
    return pane(843, 161, 1077, 620, ["Package", "Device", "Schematic"], f"<svg width=1077 height=544 style='display:block;background:#fff'>{s}</svg>", 0, tb="left right zin zout fit search")
def ports(rows, foc=None):
    body = [[f"<span style='padding-left:8px'>{a}</span>", d, (f"<span class='in f' style='width:110px'>{p}</span>" if foc == (i, 0) else p), b, (f"<span class='in f' style='width:180px'>{s} &#9662;</span>" if foc == (i, 1) else s), v, dr, sl] for i, (a, d, p, b, s, v, dr, sl) in enumerate(rows)]
    return results(table(["Name", "Direction", "Package Pin", "Bank", "I/O Std", "Vcco", "Drive Strength", "Slew Type"], body, 0 if foc and foc[0] == 0 else 1 if foc else None, "font-size:19px;line-height:32px"), on=5, names=["Tcl Console", "Messages", "Log", "Reports", "Design Runs", "I/O Ports"])
iop = lambda use, rows, foc=None, over="", xdc=0: main(SYB + ("" if not xdc else " *"), NS() + props() + package(use) + ports(rows, foc), on="Synthesis", sub=subs_, ren={"Open Synthesized Design": "Synthesized Design"}, short=("IP Integrator", "Simulation", "RTL Analysis"), layout="I/O Planning", over=over)
c0, l0 = ("clk", "IN", "", "", "default (LVCMOS18)", "1.800", "", ""), ("led", "OUT", "", "", "default (LVCMOS18)", "1.800", "12", "SLOW")
c1, l1 = ("clk", "IN", "E3", "35", "LVCMOS33*", "3.300", "", ""), ("led", "OUT", "H5", "35", "LVCMOS33*", "3.300", "12", "SLOW")
CK, LD = {"E3": ("clk", "#2f7de1")}, {"H5": ("led", "#1fa01f")}
W["p_0"] = iop({}, [c0, l0])
W["p_1"] = iop(CK, [("clk", "IN", "E3", "35", "default (LVCMOS18)", "1.800", "", ""), l0], (0, 0))
W["p_2"] = iop(CK, [c1, l0], (0, 1))
W["p_3"] = iop({**CK, **LD}, [c1, l1])
W["p_save"] = iop({**CK, **LD}, [c1, l1], over=dlg("Save Constraints", 760, 460, "<div style='padding:22px 30px;line-height:44px'>Choose a target file to write the new constraints to.<br>" + rd("Create a new file", 1) + f"<div style='padding-left:34px'><span style='display:inline-block;width:160px'>File type:</span><span class=in style='width:320px'>XDC &#9662;</span><br><span style='display:inline-block;width:160px'>File name:</span><span class='in f' style='width:320px'>arty</span></div>" + rd("Select an existing file") + "</div>", ("Cancel", "*OK")))
XDC = """set_property PACKAGE_PIN E3 [get_ports clk]
set_property PACKAGE_PIN H5 [get_ports led]
set_property IOSTANDARD LVCMOS33 [get_ports clk]
set_property IOSTANDARD LVCMOS33 [get_ports led]
create_clock -period 10.000 -name clk [get_ports clk]"""
sr = lambda sel=2, f="arty.xdc", **k: sources(sel=sel, xdc=(f + " (target)",), sim="tb (tb.v) (1)", **k)
xd = lambda txt, name="arty.xdc", res=None, **k: main(PM, sr(f=name) + props() + editor(name, txt, lang="t", **k) + (res or results(runs(s="synth_design Complete!", sv=S1))))
W["p_xdc4"] = xd(XDC[:XDC.index("create")].rstrip()); W["p_xdc"] = xd(XDC)
MA = """## Clock signal
#set_property -dict { PACKAGE_PIN E3 IOSTANDARD LVCMOS33 } [get_ports { CLK100MHZ }];

## Switches
#set_property -dict { PACKAGE_PIN A8  IOSTANDARD LVCMOS33 } [get_ports { sw[0] }];
#set_property -dict { PACKAGE_PIN C11 IOSTANDARD LVCMOS33 } [get_ports { sw[1] }];

## LEDs
#set_property -dict { PACKAGE_PIN H5  IOSTANDARD LVCMOS33 } [get_ports { led[0] }];
#set_property -dict { PACKAGE_PIN J5  IOSTANDARD LVCMOS33 } [get_ports { led[1] }];
#set_property -dict { PACKAGE_PIN T9  IOSTANDARD LVCMOS33 } [get_ports { led[2] }];
#set_property -dict { PACKAGE_PIN T10 IOSTANDARD LVCMOS33 } [get_ports { led[3] }];

## Buttons
#set_property -dict { PACKAGE_PIN D9  IOSTANDARD LVCMOS33 } [get_ports { btn[0] }];"""
small = lambda h: h.replace("font:20px/29px", "font:17px/29px")
W["p_mas"] = small(xd(MA, "Arty-A7-35-Master.xdc"))
ML = MA.split("\n"); ML[1] = ML[1][1:].replace("CLK100MHZ", "clk"); ML[8] = ML[8][1:].replace("led[0]", "led")
W["p_mas2"] = small(xd("\n".join(ML), "Arty-A7-35-Master.xdc"))
W["p_add"] = main(PM, sources(sel=0, **N2) + props() + summ() + results(runs()), over=wizard(0, 3, "Add Sources", "What do you want to add?", "<div style='line-height:64px;font-size:21px'>" + "".join(rd(t, i == 0) for i, t in enumerate(["Add or create constraints", "Add or create design sources", "Add or create simulation sources"])) + "</div>", title="Add Sources", btns=("Cancel", "*Next")))
W["p_wiz"] = main(SYB, NS() + props() + package({**CK, **LD}) + ports([c1, l1]), on="Synthesis", sub=subs_, ren={"Open Synthesized Design": "Synthesized Design"}, short=("IP Integrator", "Simulation", "RTL Analysis"), layout="I/O Planning",
    over=wizard(0, 3, "Primary Clocks", "These clocks come in from outside, and nobody has said how fast they are.", "<b>Recommended Constraints</b><div style='height:12px'></div>" + table(["Object", "Name", "Frequency (MHz)", "Period (ns)", "Rise At (ns)", "Fall At (ns)"], [["<span class='cb on'></span>clk", "clk", "<b>100.000</b>", "10.000", "0.000", "5.000"]], 0, "font-size:21px;line-height:38px") + "<div style='height:40px'></div><b>Tcl Command Preview</b><div class=code style='margin-top:12px;border:1px solid #dfe3e8;padding:14px'>create_clock -period 10.000 -name clk -waveform {0.000 5.000} [get_ports clk]</div>", title="Timing Constraints Wizard", btns=("Cancel", "Back", "Next", "*Skip to Finish")))
W["p_nom"] = xd(XDC.replace("H5 [get_ports led]", "H5 [get_ports LED]"), mark=2, res=results(msgs([(CR, "No ports matched 'LED'. &nbsp; <span class=lk>[arty.xdc:2]</span>"), (CR, "'set_property' expects at least one object. &nbsp; <span class=lk>[arty.xdc:2]</span>")], [("Critical warning", CR, 2)]), on=1))
W["p_drc"] = xd("\n".join(XDC.split("\n")[i] for i in (0, 2, 4)), res=results(msgs([(RD, "[DRC NSTD-1] Unspecified I/O Standard: 1 out of 2 logical ports use I/O standard value 'DEFAULT'. Problem ports: led."), (RD, "[DRC UCIO-1] Unconstrained Logical Port: 1 out of 2 logical ports have no user assigned location. Problem ports: led.")], [("Error", RD, 2)]), on=1))
B4 = """set_property PACKAGE_PIN H5  [get_ports {led[0]}]
set_property PACKAGE_PIN J5  [get_ports {led[1]}]
set_property PACKAGE_PIN T9  [get_ports {led[2]}]
set_property PACKAGE_PIN T10 [get_ports {led[3]}]
set_property IOSTANDARD LVCMOS33 [get_ports {led[*]}]"""
W["p_bus"] = xd(B4)
