"windows of part 4: elaborated design, synthesis, schematic, messages, utilization"
from win import *; from w1 import cb, rd, PM, summ, start
import pathlib; V = pathlib.Path(__file__).parents[1] / "verilog"; W = {}
BN = (V / "blinkn.v").read_text().rstrip(); N2 = dict(xdc=(), sim="tb (tb.v) (1)")
SW, SH = 1077, 582   # inside of the schematic window
def cell(x, y, w, h, name, typ, ins=(), outs=(), sel=0, c="#fffbe0"):
    "ins/outs = [(label, y offset)]"
    s = f"<rect x={x} y={y} width={w} height={h} rx=3 fill='{'#cfe3ff' if sel else c}' stroke='{'#0f6fff' if sel else '#8a7a2a'}' stroke-width={4 if sel else 2} /><text x={x + w / 2} y={y - 10} text-anchor=middle font-size=17 fill='#1a63d8'>{name}</text><text x={x + w / 2} y={y + h + 22} text-anchor=middle font-size=17 fill='#555'>{typ}</text>"
    for t, o in ins: s += f"<path d='M{x - 14} {y + o}h14' stroke='#2a7d2a' stroke-width=2 /><text x={x + 7} y={y + o + 6} font-size=16 fill='#333'>{t}</text>"
    for t, o in outs: s += f"<path d='M{x + w} {y + o}h14' stroke='#2a7d2a' stroke-width=2 /><text x={x + w - 7} y={y + o + 6} text-anchor=end font-size=16 fill='#333'>{t}</text>"
    return s
wire = lambda d, hot=0, bus=0: f"<path d='{d}' fill=none stroke='{'#e07a00' if hot else '#2a9d2a'}' stroke-width={5 if bus else 2.4} />"
port = lambda x, y, t, out=0: f"<path d='M{x} {y - 11}h26l12 11l-12 11h-26z' fill='#fff' stroke='#333' stroke-width=2 /><text x={x + 46 if out else x - 8} y={y + 6} text-anchor={'start' if out else 'end'} font-size=18 fill='#111'>{t}</text>"
def sch(body, stat, names=("Project Summary", "blink.v", "Schematic"), on=2, over=""):
    return pane(843, 161, 1077, 620, list(names), f"<div style='position:relative'><div class=a style='left:330px;top:-38px;line-height:36px;font-size:17px;color:#1766d6'>{stat}</div><svg width={SW} height={SH - 38} style='display:block;background:#fff'>{body}</svg></div>", on, tb="left right zin zout fit search plus minus")
def rtl(sel=""):
    return sch(port(90, 330, "clk") + cell(330, 120, 150, 120, "count0_i", "RTL_ADD", [("I0", 34), ("I1", 86)], [("O", 60)], sel == "add") + cell(620, 190, 150, 170, "count_reg[26:0]", "RTL_REG", [("C", 140), ("D", 50)], [("Q", 50)], sel == "reg") + port(960, 240, "led", 1)
        + wire("M128 330H606") + wire("M494 180H550V240H606", 0, 1) + wire("M784 240H850V60H280V154H316", 0, 1) + wire("M850 240H960") + "<text x=286 y=212 font-size=16 fill='#333' text-anchor=end>+1</text>" + wire("M292 206H316") + "<text x=880 y=228 font-size=16 fill='#777'>bit 26</text>", "2 Cells &nbsp; 2 I/O Ports &nbsp; 31 Nets")
def gates(sel=""):
    b = port(70, 470, "clk") + cell(140, 440, 80, 60, "clk_IBUF_inst", "IBUF", [("I", 30)], [("O", 30)], sel == "ibuf") + cell(300, 440, 80, 60, "clk_IBUF_BUFG_inst", "BUFG", [("I", 30)], [("O", 30)], sel == "bufg") + wire("M108 470H126") + wire("M234 470H286")
    b += cell(150, 90, 90, 60, "count[0]_i_1", "LUT1", [("I0", 30)], [("O", 30)], sel == "lut")
    for i in range(7): b += f"<rect x=390 y={58 + i * 50} width=110 height=40 rx=3 fill='{'#cfe3ff' if sel == 'carry' else '#fffbe0'}' stroke='{'#0f6fff' if sel == 'carry' else '#8a7a2a'}' stroke-width=2 /><text x=445 y={84 + i * 50} text-anchor=middle font-size=15 fill='#333'>CARRY4</text>" + (wire(f"M445 {98 + i * 50}v10") if i < 6 else "")
    b += "<text x=445 y=44 text-anchor=middle font-size=17 fill='#1a63d8'>7 x CARRY4</text><text x=694 y=44 text-anchor=middle font-size=17 fill='#1a63d8'>27 x FDRE</text>"
    for i in range(27):
        r, c = divmod(i, 4); b += f"<rect x={600 + c * 48} y={58 + r * 50} width=40 height=40 rx=3 fill='{'#cfe3ff' if sel == 'ff' else '#fffbe0'}' stroke='{'#0f6fff' if sel == 'ff' else '#8a7a2a'}' stroke-width=2 /><path d='M{600 + c * 48} {84 + r * 50}l8 5l-8 5' stroke='#8a7a2a' stroke-width=1.6 fill=none /><text x={620 + c * 48} y={78 + r * 50} text-anchor=middle font-size=13 fill='#333'>{i}</text>"
        if not c: b += wire(f"M500 {78 + r * 50}H600", 0, 1)
    b += wire("M254 120H330V78H390") + wire("M394 470H560V408H596", 1) + wire("M560 408V78", 1) + cell(860, 368, 80, 60, "led_OBUF_inst", "OBUF", [("I", 30)], [("O", 30)], sel == "obuf") + port(985, 398, "led", 1) + wire("M954 398H985") + wire("M736 378H810V398H846")
    return sch(b, "38 Cells &nbsp; 2 I/O Ports")
def nl(rows, sel=None): return pane(283, 161, 560, 430, ["Netlist", "Sources"], tree(rows), tb="search col exp")
EL = [(0, 1, "", "<b>blink</b>"), (1, 0, "dir", "Nets <span class=dim>(31)</span>"), (1, 1, "dir", "Leaf Cells <span class=dim>(2)</span>")]
NE = lambda s=0: nl(EL + [(2, None, "#d79b00", "count0_i <span class=dim>(RTL_ADD)</span>", s == 1), (2, None, "#d79b00", "count_reg[26:0] <span class=dim>(RTL_REG)</span>", s == 2)])
NS = lambda s="": nl([(0, 1, "", "<b>blink</b>"), (1, 0, "dir", "Nets"), (1, 1, "dir", "Leaf Cells <span class=dim>(38)</span>")] + [(2, None, "#d79b00", f"{a} <span class=dim>({t})</span>", s == k) for a, t, k in [("clk_IBUF_BUFG_inst", "BUFG", "bufg"), ("clk_IBUF_inst", "IBUF", "ibuf"), ("count[0]_i_1", "LUT1", "lut"), ("count_reg[0]", "FDRE", "ff"), ("count_reg[0]_i_1", "CARRY4", "carry"), ("led_OBUF_inst", "OBUF", "obuf")]])
ELB = "<b>Elaborated Design</b> - xc7a35ticsg324-1L"; SYB = "<b>Synthesized Design</b> - synth_1 | xc7a35ticsg324-1L"
sub = {"Open Elaborated Design": ["Report Methodology", "Report DRC", "Schematic"]}; subs_ = {"Open Synthesized Design": ["Set Up Debug", "Report Timing Summary", "Report Utilization", "Report Power", "Schematic"]}
base = lambda **k: main(PM, sources(sel=1, **N2) + props() + editor("blink.v", BN) + results(runs(**{x: k.pop(x) for x in ("s", "i", "sv", "iv") if x in k})), **k)
W["y_el0"] = base(hot="Open Elaborated Design")
W["y_rtl"] = main(ELB, NE() + props() + rtl() + results(runs()), on="RTL Analysis", sub=sub, hot="Schematic", ren={"Open Elaborated Design": "Elaborated Design"}, short=("IP Integrator",))
W["y_reg"] = main(ELB, NE(2) + props("<div style='padding:8px 16px;line-height:32px'><b>count_reg[26:0]</b><br>Reference name: &nbsp; RTL_REG<br>Number of cell pins: &nbsp; 55</div>", name="Cell Properties") + rtl("reg") + results(runs()), on="RTL Analysis", sub=sub, ren={"Open Elaborated Design": "Elaborated Design"}, short=("IP Integrator",),
    over="<div class='a dlg' style='left:1560px;top:470px;width:300px;padding:6px 0;line-height:38px'>" + "".join(f"<div style='padding-left:22px;{'background:#dcebff' if t == 'Go to Source' else ''}'>{t}</div>" for t in ["Cell Properties", "Go to Source", "Expand Cone", "Highlight"]) + "</div>")
W["y_src"] = main(ELB, NE(2) + props() + editor("blink.v", BN, cur=9, tabs_=("Project Summary", "Schematic")) + results(runs()), on="RTL Analysis", sub=sub, ren={"Open Elaborated Design": "Elaborated Design"}, short=("IP Integrator",))
row = lambda k, v: f"<div style='margin-bottom:22px'><span style='display:inline-block;width:210px'>{k}</span><span class=in style='width:380px'>{v} &#9662;</span></div>"
W["y_go"] = base(hot="Run Synthesis", over=dlg("Launch Runs", 760, 430, "<div style='padding:22px 30px'>Launch the selected synthesis or implementation runs.<div style='height:20px'></div>" + row("Launch directory:", "&lt;Default Launch Directory&gt;") + "<b>Options</b><div style='height:12px'></div>" + rd("Launch runs on local host: &nbsp; Number of jobs: <span class=in style='width:80px'>4 &#9662;</span>", 1) + "<div style='height:10px'></div>" + rd("Generate scripts only") + "</div>", ("Cancel", "*OK")))
LOG = """Start RTL Elaboration
Start RTL Component Statistics
  +---Adders :     2 Input   27 Bit   Adders := 1
  +---Registers :           27 Bit   Registers := 1
Start Cross Boundary and Area Optimization
Start Technology Mapping
Start IO Insertion"""
W["y_log"] = main(PM, sources(sel=1, **N2) + props() + editor("blink.v", BN) + results("<div class=code style='padding:8px 18px;line-height:28px'>" + "".join(f"<div>{E(x)}</div>" for x in LOG.split("\n")) + "</div>", on=2), stat="Running synth_design &nbsp; <u>Cancel</u>", on="Synthesis")
done = lambda t, opts: dlg(t, 560, 400, f"<div style='padding:22px 34px;line-height:46px'>{ic('check', 26)} {t.split()[0]} successfully completed.<br><b>Next</b><br>" + "".join(rd(o, i == 1) for i, o in enumerate(opts)) + "</div>", ("Cancel", "*OK"))
S1 = ["", "", "", "", "", "1", "27", "0", "0", "00:00:41"]
W["y_done"] = base(s="synth_design Complete!", sv=S1, over=done("Synthesis Completed", ["Run Implementation", "Open Synthesized Design", "View Reports"]))
sy = lambda sel="", **k: main(SYB, NS(sel) + props() + gates(sel) + results(runs(s="synth_design Complete!", sv=S1)), on="Synthesis", sub=subs_, ren={"Open Synthesized Design": "Synthesized Design"}, short=("IP Integrator", "Simulation", "RTL Analysis"), **k)
W["y_net"] = sy(hot="Schematic")
for q in ("ff", "carry", "lut", "bufg"): W["y_" + q] = sy(q)
UT = [["Slice LUTs", 1, 20800, "&lt; 0.01"], ["Slice Registers", 27, 41600, "0.06"], ["F7 Muxes", 0, 16300, "0.00"], ["Block RAM Tile", 0, 50, "0.00"], ["DSPs", 0, 90, "0.00"], ["Bonded IOB", 2, 210, "0.95"], ["BUFGCTRL", 1, 32, "3.13"]]
W["y_util"] = main(SYB, NS() + props() + pane(843, 161, 1077, 620, ["Schematic", "Utilization"], "<div style='padding:20px 24px;font-size:20px'><b>Summary</b><div style='height:14px'></div>" + table(["Resource", "Utilization", "Available", "Utilization %"], UT, style="font-size:21px;line-height:34px") + "</div>", 1, tb="search col exp") + results(runs(s="synth_design Complete!", sv=S1)), on="Synthesis", sub=subs_, hot="Report Utilization", ren={"Open Synthesized Design": "Synthesized Design"}, short=("IP Integrator", "Simulation", "RTL Analysis"))
dot = lambda c: f"<span style='display:inline-block;width:18px;height:18px;border-radius:4px;background:{c};margin:0 10px 0 0;vertical-align:-3px'></span>"
def msgs(rows, cnt): return "<div class=a style='left:150px;top:44px;font-size:17px'>" + "".join(f"<span style='margin-right:22px'><span class='cb on' style='margin-right:6px'></span>{dot(c)}{t} ({n})</span>" for t, c, n in cnt) + "</div><div style='padding:6px 20px;line-height:36px;font-size:18.5px'>" + "".join(f"<div>{dot(c)}{t}</div>" for c, t in rows) + "</div>"
RD, CR, WN, IN = "#d62828", "#e8590c", "#f2b705", "#2f7de1"
LV = """`timescale 1ns / 1ps
module lamp(
  input  on,
  input  [1:0] mode,
  output reg led
);

  always @(*)
    if (on) led = mode[0];

endmodule"""
W["y_msg"] = main(PM, sources(sel=1, **N2) + props() + editor("blink.v", BN) + results(msgs([(RD, "Error: the work stops here. You have to repair it."), (CR, "Critical warning: it goes on, but very likely it's wrong."), (WN, "Warning: please read it once."), (IN, "Info: only for your information.")], [("Error", RD, 1), ("Critical warning", CR, 1), ("Warning", WN, 1), ("Info", IN, 1)]), on=1), on="Synthesis")
W["y_lat"] = main(PM, sources(top="lamp (lamp.v)", sel=1, xdc=(), sim="lamp (lamp.v)") + props() + editor("lamp.v", LV) + results(msgs([(WN, "[Synth 8-327] inferring latch for variable 'led_reg' &nbsp; <span class=lk>[lamp.v:9]</span>"), (IN, "Synthesis finished with 0 errors, 0 critical warnings and 1 warnings.")], [("Warning", WN, 1), ("Info", IN, 21)]), on=1), on="Synthesis", proj="lamp")
W["y_lat2"] = main(PM, sources(top="lamp (lamp.v)", sel=1, xdc=(), sim="lamp (lamp.v)") + props() + editor("lamp.v", LV.replace("led = mode[0];", "led = mode[0];\n    else    led = 0;")) + results(msgs([(IN, "Synthesis finished with 0 errors, 0 critical warnings and 0 warnings.")], [("Info", IN, 20)]), on=1), on="Synthesis", proj="lamp")
st = lambda k, v: f"<div style='display:flex;border:1px solid #e3e7ec;border-top:0;line-height:42px;font-size:19px'><span style='width:420px;padding-left:16px;background:#f7f8fa'>{k}</span><span style='padding-left:16px'>{v}</span></div>"
W["y_set"] = base(over=dlg("Settings", 1240, 760, "<div class=a style='left:0;top:42px;width:300px;bottom:72px;background:#f7f8fa;border-right:1px solid #dfe3e8;padding:16px 0;line-height:40px'><b style='padding-left:16px'>Project Settings</b>" + "".join(f"<div style='padding-left:34px;{'background:#dcebff' if t == 'Synthesis' else ''}'>{t}</div>" for t in ["General", "Simulation", "Elaboration", "Synthesis", "Implementation", "Bitstream", "IP"]) + "</div><div class=a style='left:330px;top:62px;width:870px'><b style='font-size:22px'>Synthesis</b><div style='height:16px'></div>" + row("Strategy:", "Vivado Synthesis Defaults") + "<div style='border-top:1px solid #e3e7ec'></div>" + st("-flatten_hierarchy", "rebuilt &#9662;") + st("-directive", "Default &#9662;") + st("-fsm_extraction", "auto &#9662;") + st("-resource_sharing", "auto &#9662;") + st("-bufg", "12") + st("-max_dsp", "-1") + "</div>", ("Cancel", "-Apply", "*OK")))
