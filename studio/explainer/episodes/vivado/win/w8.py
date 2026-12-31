"windows of part 8: timing reports, a design that is too slow, the repair, rules for clocks"
from win import *; from w1 import cb, rd, PM
from w4 import S1, RD, CR, WN, msgs, row
from w6 import nlst, dev, SL, nets, IMB, subi, RI, runs, results
import w6
W = {}
CALC = """`timescale 1ns / 1ps
(* use_dsp = "yes" *)
module calc (
  input             clk,
  input       [7:0] a, b, c, d,
  output reg [31:0] y
);
  reg [7:0] ra, rb, rc, rd;

  always @(posedge clk) begin
    ra <= a;  rb <= b;  rc <= c;  rd <= d;
    y  <= ra * rb * rc * rd;
  end
endmodule"""
FIX = """  reg  [7:0] ra, rb, rc, rd;
  reg  [7:0] c2, d2, d3;
  reg [15:0] m1;
  reg [23:0] m2;

  always @(posedge clk) begin
    ra <= a;  rb <= b;  rc <= c;  rd <= d;
    m1 <= ra * rb;   c2 <= rc;   d2 <= rd;
    m2 <= m1 * c2;   d3 <= d2;
    y  <= m2 * d3;
  end
endmodule"""
proj = lambda h, a="blink", b="calc": h.replace("blink - [C:/fpga/blink/blink.xpr]", "calc - [C:/fpga/calc/calc.xpr]").replace("blink (blink.v)", "calc (calc.v)").replace("tb (tb.v) (1)", "tb (tb.v) (1)").replace("</b> - blink", "</b> - calc").replace("<b>blink</b>", "<b>calc</b>")
def tim(on, body, nav_=None, ban=IMB, over="", hot=None, d=None, names=None):
    items = [(0, "General Information"), (0, "Timer Settings"), (0, "Design Timing Summary"), (0, "Clock Summary (1)"), (0, "Check Timing (" + (nav_ or "1") + ")"), (0, "Intra-Clock Paths"), (1, "clk"), (2, "Setup"), (2, "Hold"), (2, "Pulse Width"), (0, "Inter-Clock Paths"), (0, "User Ignored Paths"), (0, "Unconstrained Paths")]
    nv = "".join(f"<div style='padding-left:{14 + a * 24}px;{'background:#dcebff' if t == on else ''}'>{t}</div>" for a, t in items)
    top = pane(283, 161, 560, 300, ["Netlist", "Sources"], w6.tree([(0, 1, "", "<b>blink</b>"), (1, 0, "dir", "Nets"), (1, 0, "dir", "Leaf Cells")]), tb="search col exp") + pane(843, 161, 1077, 300, ["Project Summary", "Device"], d or dev(use=SL, nets=nets, x0=40, x1=115, y0=36, y1=76, H_=224), on=1, tb="undo redo zin zout fit search route")
    return main(ban, top + pane(283, 461, 1637, 619, names or [*RES[:-1], "Timing", "Design Runs"], f"<div class=a style='left:0;top:76px;width:330px;bottom:0;border-right:1px solid #dfe3e8;background:#f7f8fa;line-height:36px;font-size:18px;padding-top:8px'>{nv}</div><div class=a style='left:360px;top:92px;right:16px'>{body}</div>", on=4, tb="search col exp"), on="Implementation", sub=subi, over=over, hot=hot, **RI)
def dts(w, t, f, n, wh="0.263", ok=1, wp="4.500", np="28"):
    c = "#1a7a2e" if ok else "#d0021b"; k = lambda T, L: f"<div style='display:inline-block;width:415px;vertical-align:top'><b style='font-size:21px'>{T}</b>" + "".join(f"<div style='line-height:46px;white-space:nowrap'><span class=dim style='display:inline-block;width:270px;white-space:nowrap;font-size:18px'>{a}</span><span style='white-space:nowrap'>{b}</span></div>" for a, b in L) + "</div>"
    red = lambda x: x if ok else f"<b style='color:#d0021b'>{x}</b>"
    return "<b style='font-size:23px'>Design Timing Summary</b><div style='height:20px'></div>" + k("Setup", [("Worst Negative Slack (WNS):", red(w)), ("Total Negative Slack (TNS):", red(t)), ("Number of Failing Endpoints:", red(f)), ("Total Number of Endpoints:", n)]) + k("Hold", [("Worst Hold Slack (WHS):", wh + " ns"), ("Total Hold Slack (THS):", "0.000 ns"), ("Number of Failing Endpoints:", "0"), ("Total Number of Endpoints:", n)]) + k("Pulse Width", [("Worst Pulse Width (WPWS):", wp + " ns"), ("Total Pulse Width (TPWS):", "0.000 ns"), ("Number of Failing Endpoints:", "0"), ("Total Number of Endpoints:", np)]) + f"<div style='margin-top:26px;color:{c};font-size:21px'>{'All user specified timing constraints are met.' if ok else 'Timing constraints are not met.'}</div>"
W["t_sum"] = tim("Design Timing Summary", dts("7.746 ns", "0.000 ns", "0", "27"), hot="Report Timing Summary")
HD = ["Name", "Slack", "Levels", "From", "To", "Total Delay", "Logic Delay", "Net Delay", "Requirement"]
fs = "font-size:19px;line-height:40px"
W["t_path"] = tim("Setup", table(HD, [["Path 1", "<b>7.746</b>", "7", "count_reg[1]/C", "count_reg[26]/D", "2.268", "1.632", "0.636", "10.0"], ["Path 2", "7.767", "7", "count_reg[1]/C", "count_reg[24]/D", "2.247", "1.611", "0.636", "10.0"], ["Path 3", "7.841", "7", "count_reg[1]/C", "count_reg[25]/D", "2.173", "1.537", "0.636", "10.0"]], 0, fs))
def slot(hd, rows, res, bad=0): return f"<b style='font-size:22px'>{hd}</b><div style='height:10px'></div>" + table(["What", "Delay (ns)", "Time (ns)"], rows, None, "font-size:19px;line-height:33px;width:760px") + f"<div style='margin-top:14px;font-size:22px'>Slack = 10.000 &#8722; {res[0]} = <b style='color:{'#d0021b' if bad else '#1a7a2e'}'>{res[1]} ns</b></div>"
W["t_one"] = tim("Setup", slot("Path 1: count_reg[1] &#8594; count_reg[26]", [["flip-flop count_reg[1] gives its bit", "0.456", "0.456"], ["road to the first adder", "0.636", "1.092"], ["7 x CARRY4, the ladder", "1.176", "2.268"], ["setup time and clock corrections", "&#8722;0.014", "2.254"]], ("2.254", "7.746")))
calcS = dict(w="&#8722;4.201 ns", t="&#8722;128.960 ns", f="32", n="64", ok=0, np="4")
DC = dev(use=[(x, y, "#ff5fd0") for x, y in [(90, 60), (90, 61), (90, 62), (91, 60)]], nets=[([(91, 60), (96, 60), (96, 63), (99, 63)], "#ff5b5b", 3)], x0=40, x1=115, y0=36, y1=76, H_=224)
W["t_code"] = proj(main(PM, sources(sel=1) + props() + editor("calc.v", CALC) + results(runs(s="synth_design Complete!", i="route_design Complete, Failed Timing!", sv=["", "", "", "", "", ""][:0] + S1[:5] + ["0", "0", "0", "3", "00:00:44"], iv=["<b style='color:#d0021b'>&#8722;4.201</b>", "<b style='color:#d0021b'>&#8722;128.960</b>", "0.214", "0.000", "0.081", "0", "0", "0", "3", "00:01:03"]))))
W["t_bad"] = proj(tim("Design Timing Summary", dts(**calcS, wh="0.214"), d=DC))
HR = lambda s: f"<b style='color:#d0021b'>{s}</b>"
W["t_list"] = proj(tim("Setup", table(HD, [["Path " + str(k + 1), HR("&#8722;" + s), "1", "ra_reg[" + f + "]", "y_reg[" + g + "]", a, "8.041", n, "10.0"] for k, (s, f, g, a, n) in enumerate([("4.201", "3", "31", "10.241", "2.200"), ("4.188", "3", "30", "10.228", "2.187"), ("4.170", "5", "31", "10.210", "2.169"), ("4.153", "5", "29", "10.193", "2.152")])], 0, fs), d=DC))
W["t_det"] = proj(tim("Setup", slot("Path 1: ra_reg[3] &#8594; y_reg[31]", [["multiplier 1, from the clock to its result", "4.200", "4.200"], ["road", "1.100", "5.300"], ["multiplier 2", "3.841", "9.141"], ["road", "1.100", "10.241"], ["multiplier 3, until its register", "3.900", "14.141"], ["clock corrections", "0.060", "14.201"]], ("14.201", "&#8722;4.201"), 1), d=DC))
W["t_fix"] = proj(main(PM, sources(sel=1) + props() + editor("calc.v", FIX, first=7) + results(runs(s="synth_design Complete!", i="route_design Complete!", sv=S1[:5] + ["0", "24", "0", "3", "00:00:44"], iv=["4.486", "0.000", "0.187", "0.000", "0.080", "0", "24", "0", "3", "00:00:58"]))))
W["t_ok"] = proj(tim("Design Timing Summary", dts("4.486 ns", "0.000 ns", "0", "128", "0.187", np="28"), d=DC))
XC = """## the clock: 100 MHz
create_clock -period 10.000 -name clk [get_ports clk]

## a slow button: nobody cares, when exactly it comes
set_false_path -from [get_ports btn]

## this way may take two beats
set_multicycle_path 2 -setup -from [get_cells a_reg*] -to [get_cells b_reg*]
set_multicycle_path 1 -hold  -from [get_cells a_reg*] -to [get_cells b_reg*]

## two clocks, that don't know each other
set_clock_groups -asynchronous -group clkA -group clkB"""
xd = lambda c: main(PM, sources(sel=2) + props() + editor("arty.xdc", c, lang="t") + results(runs(s="synth_design Complete!", sv=S1, i="route_design Complete!", iv=w6.S2)))
W["t_xdc"] = xd(XC)
W["t_io"] = xd("create_clock -period 10.000 -name clk [get_ports clk]\n\n## the chip outside needs some time, too\nset_input_delay  -clock clk -max 3.0 [get_ports data_in]\nset_input_delay  -clock clk -min 1.0 [get_ports data_in]\nset_output_delay -clock clk -max 2.0 [get_ports data_out]\nset_output_delay -clock clk -min -1.0 [get_ports data_out]")
W["t_no"] = tim("Check Timing (28)", "<b style='font-size:23px'>Check Timing</b><div style='height:18px'></div>" + table(["Timing Check", "Count", "Worst Severity"], [["<b>no_clock</b>", "27", HR("High")], ["unconstrained_internal_endpoints", "27", HR("High")], ["no_output_delay", "1", HR("High")], ["no_input_delay", "0", ""], ["loops", "0", ""], ["latch_loops", "0", ""]], 0, "font-size:20px;line-height:42px;width:900px"), nav_="28")
SY = """  // a signal from another clock, or a button
  (* ASYNC_REG = "TRUE" *) reg s1, s2;

  always @(posedge clk) begin
    s1 <= button;   // may be undecided
    s2 <= s1;       // now it's safe
  end"""
W["t_syn"] = main(PM, sources(sel=1) + props() + editor("blink.v", SY) + results(runs(s="synth_design Complete!", sv=S1, i="route_design Complete!", iv=w6.S2)))
