"windows of part 6: implementation and the device window (map of the real XC7A35T from fpgdie.json)"
from win import *; from w1 import cb, rd, PM, summ
from w4 import N2, BN, msgs, RD, CR, WN, IN, row, S1, done, base as _b
import json, pathlib
D = json.loads((pathlib.Path(__file__).parents[3] / "src/course/fpgdie.json").read_text()); RUN = [(k, *D["v"][i * 3:i * 3 + 3]) for i, k in enumerate(D["k"])]
KC = dict(L="#1f6fb0", M="#2b8fd0", B="#8a5cf6", D="#e08a1e", O="#1f9d6b", o="#1f9d6b", C="#c2334d", P="#c2334d", F="#c2334d", H="#7a2030", U="#94a3b8", G="#d9a800")
def dev(x0=-1, y0=-1, x1=115, y1=157, use=(), nets=(), W_=1077, H_=544, inner=0, frame=None, dim=0, regs=0):
    "part of the chip map as svg. use = [(x, y, colour)], nets = [([(x, y)...], colour, width)]"
    s = min(W_ / (x1 - x0), H_ / (y1 - y0)); ox, oy = (W_ - s * (x1 - x0)) / 2, (H_ - s * (y1 - y0)) / 2; X = lambda x: ox + (x - x0) * s; Y = lambda y: oy + (y1 - y) * s
    o = f"<rect width={W_} height={H_} fill='#05080c'/>"; U = {(u[0], u[1]): u[2] for u in use}
    for k, x, y, n in RUN:
        if x < x0 - 1 or x > x1 or y + n < y0 or y > y1: continue
        if k == "i":
            if inner:
                for j in range(n):
                    if y0 - 1 <= y + j <= y1: o += f"<rect x={X(x) + s * .14:.1f} y={Y(y + j + 1) + s * .14:.1f} width={s * .72:.1f} height={s * .72:.1f} fill=none stroke='#33475c' stroke-width=1.4 />" + "".join(f"<path d='M{X(x) + s * (.14 + .12 * q):.1f} {Y(y + j + 1) + s * .14:.1f}v{s * .72:.1f}' stroke='#1d2b3a'/>" for q in range(1, 6))
            continue
        for j in (range(n) if inner else [0]):
            hh = 1 if inner else n; c = KC.get(k, "#445")
            if inner and not y0 - 1 <= y + j <= y1: continue
            o += f"<rect x={X(x) + s * .06:.1f} y={Y(y + j + hh) + s * .06:.1f} width={s * .88:.1f} height={s * (hh - .12):.1f} fill='{c}' fill-opacity={.16 if inner else .3 if dim else .75} stroke='{c}' stroke-width={1.6 if inner else .4} />"
            if inner and k in "LM":
                for sl in (0, 1):
                    on = U.get((x, y + j)) if sl == 0 else None; sx, sy = X(x) + s * (.1 + .42 * sl), Y(y + j + 1) + s * .1
                    o += f"<rect x={sx:.1f} y={sy:.1f} width={s * .38:.1f} height={s * .8:.1f} fill='{'#0b1a26' if not on else '#10303f'}' stroke='{on or '#3c5f7c'}' stroke-width={2.6 if on else 1.2} />"
                    for q in range(4):
                        o += f"<rect x={sx + s * .03:.1f} y={sy + s * (.05 + .185 * q):.1f} width={s * .11:.1f} height={s * .13:.1f} fill='none' stroke='#4d86b5' /><rect x={sx + s * .17:.1f} y={sy + s * (.05 + .185 * q):.1f} width={s * .04:.1f} height={s * .13:.1f} fill='{'#ffb545' if on else '#3a3320'}'/><rect x={sx + s * .26:.1f} y={sy + s * (.05 + .185 * q):.1f} width={s * .09:.1f} height={s * .13:.1f} fill='{on or 'none'}' stroke='#3fae7d' />"
    if not inner:
        for (x, y), c in U.items(): o += f"<rect x={X(x):.1f} y={Y(y + 1):.1f} width={max(s, 5):.1f} height={max(s, 5):.1f} fill='{c}'/>"
    for p, c, w in nets: o += f"<path d='M" + "L".join(f"{X(a + .5):.1f} {Y(b + .5):.1f}" for a, b in p) + f"' fill=none stroke='{c}' stroke-width={w} stroke-linejoin=round />"
    if regs:
        for i, (a, b, n) in enumerate([(0, 0, "X0Y0"), (57, 0, "X1Y0"), (0, 52, "X0Y1"), (57, 52, "X1Y1"), (0, 104, "X0Y2"), (57, 104, "X1Y2")]): o += f"<rect x={X(a):.1f} y={Y(b + 52):.1f} width={57.5 * s:.1f} height={52 * s:.1f} fill=none stroke='#ffd84d' stroke-width=2 stroke-dasharray='8 6'/><text x={X(a) + 8:.1f} y={Y(b + 52) + 22:.1f} font-size=17 fill='#ffd84d'>{n}</text>"
    if frame: a, b, c, d = frame; o += f"<rect x={X(a):.1f} y={Y(d):.1f} width={(c - a) * s:.1f} height={(d - b) * s:.1f} fill=none stroke='#fff' stroke-width=3 />"
    return f"<svg width={W_} height={H_} style='display:block'>{o}</svg>"
SL = [(90, y, "#ff5fd0") for y in range(44, 51)]
CLK = [(113, 79), (100, 79), (100, 51), (60, 51)]; NET = [(60, 51), (60, 40), (86, 40), (86, 47), (90, 47)]; OUT = [(91, 50), (104, 50), (104, 54), (113, 54)]
G_, R_, Y_ = "#3df07a", "#ff5b5b", "#ffd84d"
nets = [(CLK, R_, 2.4), (NET, R_, 2.4), (OUT, G_, 2.4)]
S2 = ["7.746", "0.000", "0.263", "0.000", "0.072", "1", "27", "0", "0", "00:00:52"]
IMB = "<b>Implemented Design</b> - impl_1 | xc7a35ticsg324-1L"; subi = {"Open Implemented Design": ["Report Timing Summary", "Report Methodology", "Report DRC", "Report Utilization", "Report Power", "Schematic"]}
RI = dict(ren={"Open Implemented Design": "Implemented Design"}, short=("IP Integrator", "Simulation", "RTL Analysis", "Synthesis"))
src6 = lambda **k: sources(xdc=("arty.xdc (target)",), sim="tb (tb.v) (1)", **k)
base = lambda s="synth_design Complete!", i="Not started", iv=(), res=None, **k: main(k.pop("ban", PM), src6(sel=1) + props() + editor("blink.v", BN) + (res or results(runs(s=s, sv=S1, i=i, iv=iv))), **k)
def nlst(sel=None): return pane(283, 161, 560, 430, ["Netlist", "Sources"], tree([(0, 1, "", "<b>blink</b>"), (1, 0, "dir", "Nets"), (1, 1, "dir", "Leaf Cells <span class=dim>(38)</span>")] + [(2, None, "#d79b00", f"{a} <span class=dim>({t})</span>", sel == a) for a, t in [("clk_IBUF_BUFG_inst", "BUFG"), ("clk_IBUF_inst", "IBUF"), ("count_reg[0]", "FDRE"), ("count_reg[26]", "FDRE"), ("count_reg[0]_i_1", "CARRY4"), ("led_OBUF_inst", "OBUF")]]), tb="search col exp")
def imp(svg, pr=None, sel=None, hot=None, over="", name=("Project Summary", "Device"), extra=""): return main(IMB, nlst(sel) + (pr or props()) + pane(843, 161, 1077, 620, list(name), svg, 1, tb="left right zin zout fit search route") + results(runs(s="synth_design Complete!", sv=S1, i="write_bitstream Complete!" if extra else "route_design Complete!", iv=S2)), on="Implementation", sub=subi, hot=hot, over=over, **RI)
W = {}
W["i_go"] = base(hot="Run Implementation", over=dlg("Launch Runs", 760, 430, "<div style='padding:22px 30px'>Launch the selected synthesis or implementation runs.<div style='height:20px'></div>" + row("Launch directory:", "&lt;Default Launch Directory&gt;") + "<b>Options</b><div style='height:12px'></div>" + rd("Launch runs on local host: &nbsp; Number of jobs: <span class=in style='width:80px'>4 &#9662;</span>", 1) + "</div>", ("Cancel", "*OK")))
lg = lambda L, stat, st: base(i=st, stat=f"Running {stat} &nbsp; <u>Cancel</u>", on="Implementation", res=results("<div class=code style='padding:8px 18px;line-height:30px'>" + "".join(f"<div>{E(x)}</div>" for x in L) + "</div>", on=2))
W["i_log"] = lg(["Command: opt_design", "Command: place_design", "Phase 2 Global Placement", "Phase 3 Detail Placement", "Command: phys_opt_design", "Command: route_design"], "route_design", "Running route_design...")
W["i_done"] = base(i="route_design Complete!", iv=S2, over=done("Implementation Completed", ["Generate Bitstream", "Open Implemented Design", "View Reports"]).replace("<span class='rd on'></span>Open", "<span class='rd on'></span>Open"))
W["i_dev"] = imp(dev(use=SL, nets=nets))
W["i_reg"] = imp(dev(use=SL, dim=1, regs=1))
Z = (84, 42, 104, 52.1)
W["i_z0"] = imp(dev(use=SL, frame=(84, 42, 104, 53)))
W["i_z1"] = imp(dev(*Z, use=SL, inner=1))
chain = [([(89.72, y - .35), (89.72, y + .3)], "#ffb545", 5) for y in range(44, 51)]
W["i_z2"] = imp(dev(*Z, use=SL, inner=1, nets=[([(86, 40), (86, 50)], R_, 3)] + [([(86, y), (90, y)], R_, 2) for y in range(44, 51)] + chain + [([(89.9, 50.3), (92, 50.3), (92, 51), (104, 51)], G_, 4)]))
W["i_cel"] = imp(dev(*Z, use=SL, inner=1, nets=chain), pr=props("<div style='padding:8px 16px;line-height:31px'><b>count_reg[26]</b><br>Reference name: &nbsp; FDRE<br>Type: &nbsp; Register<br>Clock region: &nbsp; X1Y0</div>", name="Cell Properties"), sel="count_reg[26]")
def bar(v, c): return f"<div style='display:flex;align-items:center;height:36px'><span style='width:80px'>{v[0]}</span><span style='width:340px;height:20px;background:#eef1f5'><span style='display:block;width:{max(3, v[1] * 3.4)}px;height:20px;background:{c}'></span></span><span style='margin-left:10px'>{v[2]}</span></div>"
W["i_sum"] = base(i="route_design Complete!", iv=S2).replace(editor("blink.v", BN), pane(843, 161, 1077, 620, ["Project Summary", "blink.v"], "<div style='position:relative;height:540px'>" + cards([(14, 20, 510, 230, "Implementation", [("Status:", OK_ + "Complete"), ("Messages:", "<span class=lk>1 warning</span>"), ("Part:", "xc7a35ticsg324-1L"), ("Strategy:", "Defaults")]), (544, 20, 516, 230, "Timing", [("Worst Negative Slack (WNS):", "<b>7.746 ns</b>"), ("Total Negative Slack (TNS):", "0 ns"), ("Number of Failing Endpoints:", "0"), ("Total Number of Endpoints:", "27")]), (544, 270, 516, 230, "Power", [("Total On-Chip Power:", "<b>0.072 W</b>"), ("Junction Temperature:", "25.3 &#176;C"), ("Confidence level:", "Low")])]).replace(".card .r span:first-child{width:230px", ".card .r span:first-child{width:230px") + "<div class='a card' style='left:14px;top:270px;width:510px;height:230px'><h5>Utilization</h5><div style='padding:8px 12px'>" + bar(("LUT", .01, "1%"), "#2f7de1") + bar(("FF", .06, "1%"), "#2f7de1") + bar(("IO", 1, "1%"), "#2f7de1") + bar(("BUFG", 3, "3%"), "#2f7de1") + "</div></div></div>", 0).replace("<span>Worst", "<span style='width:310px'>Worst").replace("<span>Total Neg", "<span style='width:310px'>Total Neg").replace("<span>Number of F", "<span style='width:310px'>Number of F").replace("<span>Total Number", "<span style='width:310px'>Total Number"))
stt = lambda k, on, d: f"<div style='display:flex;border:1px solid #e3e7ec;border-top:0;line-height:44px;font-size:19px'><span style='width:380px;padding-left:16px;background:#f7f8fa'><b>{k}</b></span><span style='padding-left:14px;width:90px'><span class='cb{' on' if on else ''}'></span></span><span>{d}</span></div>"
W["i_set"] = base(over=dlg("Settings", 1240, 760, "<div class=a style='left:0;top:42px;width:300px;bottom:72px;background:#f7f8fa;border-right:1px solid #dfe3e8;padding:16px 0;line-height:40px'><b style='padding-left:16px'>Project Settings</b>" + "".join(f"<div style='padding-left:34px;{'background:#dcebff' if t == 'Implementation' else ''}'>{t}</div>" for t in ["General", "Simulation", "Elaboration", "Synthesis", "Implementation", "Bitstream", "IP"]) + "</div><div class=a style='left:330px;top:62px;width:870px'><b style='font-size:22px'>Implementation</b><div style='height:16px'></div>" + row("Strategy:", "Performance_Explore").replace("width:380px", "width:460px") + "<div style='border-top:1px solid #e3e7ec'></div>" + stt("opt_design", 1, "directive: Explore") + stt("power_opt_design", 0, "") + stt("place_design", 1, "directive: Explore") + stt("phys_opt_design", 1, "directive: Explore") + stt("route_design", 1, "directive: Explore") + "</div>", ("Cancel", "-Apply", "*OK")))
def rr(rows): return results(runs(s="synth_design Complete!", sv=S1, i="route_design Complete!", iv=S2).replace("</table>", "") + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</table>")
W["i_two"] = base(res=rr([["<span style='padding-left:26px'>&#9655;&nbsp;impl_2</span>", "constrs_1", "Running route_design..."] + [""] * 10 + ["Performance_Explore"]]))
W["i_err"] = main(PM, src6(sel=2) + props() + editor("arty.xdc", "set_property PACKAGE_PIN E3 [get_ports clk]\nset_property PACKAGE_PIN E3 [get_ports led]\nset_property IOSTANDARD LVCMOS33 [get_ports clk]\nset_property IOSTANDARD LVCMOS33 [get_ports led]\ncreate_clock -period 10.000 -name clk [get_ports clk]", lang="t", mark=2) + results(msgs([(CR, "Cannot set LOC property of ports, port led can not be placed on E3, because the site is occupied by clk. &nbsp; <span class=lk>[arty.xdc:2]</span>"), (RD, "[DRC UCIO-1] Unconstrained Logical Port: 1 out of 2 logical ports have no user assigned location. Problem ports: led.")], [("Error", RD, 1), ("Critical warning", CR, 1)]), on=1), on="Implementation")
