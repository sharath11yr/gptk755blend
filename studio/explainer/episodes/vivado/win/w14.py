"windows of part 14: floorplanning, checkpoints, ECO"
from win import *; from w1 import cb, rd, PM
from w4 import row
from w6 import dev, G_, R_, Y_
from w9 import mb, EMP
import random
W = {}
IM = "<b>IMPLEMENTED DESIGN</b> - impl_1 | xc7a35ticsg324-1L"
SUB = {"Open Implemented Design": ["Report Timing Summary", "Report DRC", "Report Utilization", "Schematic", "Open Dataflow Design"]}
def nl(sel=None): return pane(283, 161, 500, 430, ["Netlist", "Sources"], tree([(0, 1, "", "<b>music</b>"), (1, 0, "dir", "Nets <span class=dim>(41)</span>"), (1, 0, "#1f9d3a", "clock <span class=dim>(clk_wiz_0)</span>"), (1, 0, "#1f9d3a", "song <span class=dim>(blk_mem_gen_0)</span>", sel == "song"), (1, 1, "#1f9d3a", "logic1 <span class=dim>(player)</span>", sel in ("logic1", "two")), (2, 0, "dir", "Nets"), (2, 0, "dir", "Leaf Cells <span class=dim>(91)</span>")]))
DV = (843 - 60, 161, 1137, 919)
TB = "left right zin zout fit search route"
def v(svg, sel=None, pr=None, over="", name=("Project Summary", "Device"), xt=""): return mb(main(IM, nl(sel) + pane(283, 591, 500, 489, ["Properties"], pr or "<div style='padding:16px;color:#777'>Select an object to see properties</div>") + pane(*DV, list(name), f"<div style='position:relative;height:841px;background:#05080c'>{svg}{xt}</div>", 1, tb=TB), on="Implementation", short=("IP Integrator", "Simulation", "RTL Analysis", "Synthesis"), sub=SUB, over=over))
P, O = "#ff5fd0", "#ffb545"
MEM = [(75, 32 + i, "#ffffff") for i in range(5)]
random.seed(4); FAR = [(random.choice([10, 14, 24, 33, 51, 56, 67, 71, 91, 100]), random.randint(4, 150), P) for _ in range(16)]
random.seed(7); NEAR = [(random.choice([74, 79, 81, 84]), random.randint(29, 49), P) for _ in range(16)]
wire = lambda L, c, w: [([(75, 34), (75 + (3 if a > 75 else -3), 34), (75 + (3 if a > 75 else -3), b), (a, b)], c, w) for a, b, _ in L]
BIG = dict(W_=1135, H_=841)
W["p_far"] = v(dev(use=FAR + MEM, dim=1, nets=wire(FAR, R_, 2), **BIG))
W["p_dev"] = v(dev(use=FAR + MEM, regs=1, **BIG))
RE = (74, 28, 85, 52)
def pb(x0, y0, x1, y1, w, h, view=(-1, -1, 115, 157), name="pblock_player", dash=""):
    s = min(w / (view[2] - view[0]), h / (view[3] - view[1])); ox, oy = (w - s * (view[2] - view[0])) / 2, (h - s * (view[3] - view[1])) / 2
    return f"<svg width={w} height={h} style='position:absolute;left:0;top:0'><rect x={ox + (x0 - view[0]) * s:.1f} y={oy + (view[3] - y1) * s:.1f} width={(x1 - x0) * s:.1f} height={(y1 - y0) * s:.1f} fill='#c77dff33' stroke='#d9a3ff' stroke-width=4 {dash}/><text x={ox + (x1 - view[0]) * s + 10:.1f} y={oy + (view[3] - y1) * s + 24:.1f} font-size=21 fill='#e6c6ff' font-weight=700>{name}</text></svg>"
q_ = lambda s, on=1, k="cb": f"<span class='{k}{' on' if on else ''}'></span>{s} &nbsp; "
PLAN = f"<div style='padding:12px 18px;line-height:38px;font-size:18px'><b style='color:#1a63d8'>Create</b> &nbsp; &nbsp; Edit<br>Name: &nbsp;<span class='in f' style='width:300px'>pblock_player</span><br><b>Grid Ranges</b><br>{q_('SLICE &nbsp; <span class=dim>SLICE_X34Y25:SLICE_X41Y49</span>', 1)}<br>{q_('RAMB18 &nbsp; <span class=dim>RAMB18_X1Y10:RAMB18_X1Y19</span>', 1)}<br><b>Cells</b><br>{q_('Assign selected cells in Netlist Window', 1)}<br><b>Properties</b> &nbsp; {q_('IS_SOFT', 1)}<br><b>Snap To</b> &nbsp; {q_('Tile', 1, 'rd')} {q_('Clock Region', 0, 'rd')}<br><span class='btn sq' style='margin-left:0'>Draw Pblock</span><span class='btn go sq'>Create Pblock</span></div>"
W["p_draw"] = v(dev(use=FAR + MEM, dim=1, **BIG) + pb(*RE, 1135, 841, dash="stroke-dasharray='12 8'"), sel="two", pr=PLAN).replace("<span class='on'>Properties", "<span class='on'>Pblock Planner")
W["p_near"] = v(dev(use=NEAR + MEM, dim=1, nets=wire(NEAR, G_, 2), **BIG) + pb(*RE, 1135, 841), sel="logic1")
VW = (68, 22, 96, 54)
W["p_zoom"] = v(dev(*VW, use=NEAR, inner=1, nets=wire(NEAR, G_, 3), **BIG) + pb(*RE, 1135, 841, VW), sel="logic1")
C1 = ["create_pblock pblock_player", "add_cells_to_pblock [get_pblocks pblock_player] [get_cells {logic1 song}]", "resize_pblock [get_pblocks pblock_player] -add {SLICE_X34Y25:SLICE_X41Y49}", "resize_pblock [get_pblocks pblock_player] -add {RAMB18_X1Y10:RAMB18_X1Y19}", "", "# exactly this seat:", "set_property LOC SLICE_X36Y30 [get_cells logic1/spk_reg]", "set_property BEL AFF [get_cells logic1/spk_reg]"]
W["p_fxdc"] = mb(main(IM, pane(283, 161, 1637, 919, ["Project Summary", "Device", "arty.xdc"], code(C1, "x", first=14).replace("20px", "24px"), 2), on="Implementation", short=("IP Integrator", "Simulation", "RTL Analysis", "Synthesis"), sub=SUB))
men = lambda x, y, w, r, s=(): f"<div class=a style='left:{x}px;top:{y}px;width:{w}px;background:#fff;border:1px solid #9ab;box-shadow:0 8px 24px #0004;line-height:42px;z-index:9;font-size:20px'>" + "".join(f"<div style='padding:0 20px;{'background:#dbe9ff' if i in s else ''}'>{t}</div>" for i, t in enumerate(r)) + "</div>"
SRC = ["always @(posedge clk50)", "    if (tone_done) begin", "        spk   <= ~spk;", "        count <= 0;", "    end"]
SCH = "<svg width=1130 height=380><g fill='none' stroke='#1f9d3a' stroke-width=3><path d='M60 120H260M420 120H640M780 120H1000'/><path d='M60 240H600V165H640'/></g><g fill='#fff6d8' stroke='#b88a10' stroke-width=2.5><rect x=260 y=80 width=160 height=90 rx=6 /></g><g fill='#ffe3f6' stroke='#d01f98' stroke-width=4><rect x=640 y=80 width=140 height=120 rx=6 /></g><g font-size=20 fill='#222'><text x=290 y=132>LUT1</text><text x=672 y=132>FDRE</text><text x=640 y=230 fill='#d01f98' font-weight=700>spk_reg</text><text x=64 y=108>spk</text><text x=64 y=228>clk50</text><text x=900 y=108>spk</text></g></svg>"
W["p_xp"] = mb(main(IM, nl("logic1") + pane(283, 591, 500, 489, ["Source File Properties", "player.v"], code(SRC, first=31, cur=3, mark=3).replace("20px", "18px"), 1) + pane(783, 161, 1137, 440, ["Schematic"], SCH, 0, tb="left right zin zout fit search") + pane(783, 601, 1137, 479, ["Device"], f"<div style='background:#05080c;height:400px'>{dev(68, 27, 96, 36, use=[(79, 31, P)], inner=1, W_=1135, H_=400)}</div>", 0, tb=TB), on="Implementation", short=("IP Integrator", "Simulation", "RTL Analysis", "Synthesis"), sub=SUB))
W["p_menu"] = W["p_xp"].replace("</body>", men(1500, 330, 330, ["Cell Properties...", "Select Driver Pin", "Schematic", "Go to Source", "Highlight &nbsp; &#9656;", "Mark &nbsp; &#9656;", "Report Timing..."], (3,)) + "</body>")
W["p_dcp"] = v(dev(use=NEAR + MEM, dim=1, **BIG), over=men(295, 78, 330, ["Project &nbsp; &#9656;", "Checkpoint &nbsp; &#9656;", "Add Sources...", "Constraints &nbsp; &#9656;", "Export &nbsp; &#9656;", "Exit"], (1,)) + men(625, 120, 300, ["Write...", "Open..."], (0,)))
W["p_inc"] = v(dev(use=NEAR + MEM, dim=1, **BIG), over=dlg("Incremental Implementation", 1020, 560, "<div style='padding:26px 34px;font-size:21px;line-height:52px'>Specify the checkpoint that holds the old places and roads.<br>" + rd("Automatically use the checkpoint from the previous run", 1) + "<br>" + rd("Specify design checkpoint: &nbsp; <span class=in style='width:420px'>C:/fpga/good_day.dcp</span>") + "<br>" + rd("Disable incremental implementation") + "<br>Directive: &nbsp;<span class=in style='width:300px'>RuntimeOptimized &#9662;</span></div>", ("Cancel", "*OK")))
W["p_reuse"] = mb(main(IM, pane(283, 161, 1637, 919, ["Tcl Console", "Messages", "Log"], "<div style='padding:20px 30px;font-size:22px'><b class=code>report_incremental_reuse</b><div style='height:18px'></div>" + table(["Type", "Matched %", "Current Reuse %", "Fixed %"], [["Cells", "97.8", "<b>97.8</b>", "0.0"], ["Nets", "96.3", "<b>94.1</b>", "0.0"], ["Pins", "-", "95.0", "-"], ["Ports", "100.0", "100.0", "100.0"]], 0, "font-size:22px;line-height:50px") + "</div>", 0), on="Implementation", short=("IP Integrator", "Simulation", "RTL Analysis", "Synthesis"), sub=SUB))
def eco(over="", rt=0, pt=1, done=0):
    n = lambda t, h=0: f"<div class='i{' hot' if h else ''}' style='padding-left:38px'>{t}</div>"
    g = lambda t: f"<div class=g>&#9662; {t}</div>"
    nv = "<div class='a nav'><h4>ECO NAVIGATOR</h4>" + g("Edit") + "".join(map(n, ["Create Net", "Create Cell", "Create Port", "Create Pin", "Connect Net", "Disconnect Net", "Replace Debug Probes", "Place Cell", "Unplace Cell", "Delete Objects"])) + g("Run") + "".join(map(n, ["Check ECO", "Optimize Logical Design", "Place Design", "Optimize Physical Design", "Route Design"])) + g("Report") + n("Report Timing Summary") + n("Report DRC") + g("Program") + "".join(map(n, ["Save Checkpoint As", "Generate Bitstream", "Write Debug Probes", "Program Device"])) + "</div>"
    ck = lambda b: "<b style='color:#1a8f3a'>&#10004;</b>" if b else "&#9675;"
    rows = [["&#9662; <b>Ports</b>", "", ""], ["&nbsp; &nbsp; test_led", ck(pt), ck(pt)], ["&#9662; <b>Nets</b>", "", ""], ["&nbsp; &nbsp; beat_done", ck(pt), ck(rt)]]
    net = [([(81, 40), (81, 47), (100, 47), (100, 60), (113, 60)], Y_, 4)] if rt else []
    h = main("<b>CHECKPOINT DESIGN</b> - good_day.dcp | xc7a35ticsg324-1L", nv + pane(283, 161, 640, 919, ["Scratch Pad"], table(["Object Name", "Con", "PnR"], rows, 3, "font-size:21px;line-height:44px"), 0, tb="search col exp") + pane(923, 161, 997, 919, ["Device", "Schematic"], f"<div style='position:relative;height:841px;background:#05080c'>{dev(use=NEAR + MEM, dim=1, nets=wire(NEAR, G_, 1.6) + net, W_=995, H_=841)}</div>", 0, tb=TB), layout="ECO", over=over)
    return mb(h).replace("music - [C:/fpga/music/music.xpr]", "good_day.dcp - [C:/fpga/good_day.dcp]")
W["e_lay"] = eco(pt=0)
W["e_port"] = eco(pt=0, over=dlg("Create Port", 860, 560, "<div style='padding:26px 34px'>" + row("Port name:", "test_led").replace(" &#9662;", "") + row("Direction:", "OUT") + row("I/O standard:", "LVCMOS33") + row("Location:", "H5").replace(" &#9662;", "") + "<div style='height:16px'></div>" + cb("Connect to selected net: &nbsp; <b>beat_done</b>", 1) + "</div>", ("Cancel", "*OK")))
W["e_pad"] = eco()
W["e_ok"] = eco(rt=1)
W["p_df"] = mb(main("<b>DATAFLOW DESIGN</b> - impl_1 | xc7a35ticsg324-1L", pane(283, 161, 560, 919, ["Hierarchy"], table(["Name", "LUT", "FF", "BRAM"], [["<b>music</b>", "36", "55", "0.5"], ["&nbsp; song", "0", "0", "0.5"], ["&nbsp; logic1", "36", "55", "0"]], 1, "font-size:20px;line-height:44px")) + pane(843, 161, 1077, 919, ["Schematic"], "<svg width=1075 height=800><g stroke='#2f7de1' stroke-width=12 fill=none><path d='M330 330H560'/><path d='M760 330H960'/></g><g font-size=24 text-anchor=middle><rect x=110 y=230 width=220 height=200 rx=10 fill='#efe5ff' stroke='#7b5be0' stroke-width=4 /><text x=220 y=325>song</text><text x=220 y=358 font-size=19 fill='#666'>RAMB18E1</text><rect x=560 y=230 width=200 height=200 rx=10 fill='#e4f7ec' stroke='#1f9d3a' stroke-width=4 /><text x=660 y=340>logic1</text><text x=445 y=310 font-size=19 fill='#2f7de1'>8 bits</text><text x=900 y=310 font-size=19 fill='#2f7de1'>spk</text></g></svg>", 0, tb="left right zin zout fit search"), on="Implementation", short=("IP Integrator", "Simulation", "RTL Analysis", "Synthesis"), sub=SUB))
