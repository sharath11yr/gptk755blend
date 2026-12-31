from win import *; from wave import *; from w1 import cb, rd, addbox, sm, PM, summ, start, BLINK
from w1 import wizard
import pathlib; V = pathlib.Path(__file__).parents[1] / "verilog"; W = {}
q = vcd("/tmp/blink.vcd"); clk, led, cnt = q["tb.clk"], q["tb.led"], q["tb.uut.count"]
BN = (V / "blinkn.v").read_text().rstrip(); TB = (V / "tb_blink.v").read_text().rstrip()
TB0 = TB[:TB.index("  initial begin")] + "endmodule"
N1 = dict(xdc=(), sim="blink (blink.v)"); N2 = dict(xdc=(), sim="tb (tb.v) (1)")
W["s_par"] = main(PM, sources(sel=1, **N1) + props() + editor("blink.v", BN) + results(runs()))
add = lambda sel: wizard(0, 3, "Add Sources", "What do you want to add?", "<div style='line-height:64px;font-size:21px'>" + "".join(rd(t, t == sel) for t in ["Add or create constraints", "Add or create design sources", "Add or create simulation sources"]) + "</div>", title="Add Sources", btns=("Cancel", "*Next"))
W["s_add"] = main(PM, sources(**N1) + props() + summ() + results(runs()), over=add("Add or create simulation sources"))
W["s_file"] = main(PM, sources(**N1) + props() + summ() + results(runs()), over=wizard(0, 3, "Add or Create Simulation Sources", "Files that are only for the simulation. They never go into the chip.", addbox([], []) + cb("Include all design sources for simulation", 1), title="Add Sources", btns=("Cancel", "*Finish")) + dlg("Create Source File", 640, 360, sm.replace("blink", "tb"), ("Cancel", "*OK")))
W["s_tb0"] = main(PM, sources(sel=3, **N2) + props() + editor("tb.v", TB0) + results(runs()))
pop = lambda sel=0: "<div class='a dlg' style='left:240px;top:418px;width:480px;padding:6px 0;line-height:40px'>" + "".join(f"<div style='padding-left:22px;{'background:#dcebff' if i == sel else 'color:#a9afb8'}'>{t}</div>" for i, t in enumerate(["Run Behavioral Simulation", "Run Post-Synthesis Functional Simulation", "Run Post-Synthesis Timing Simulation", "Run Post-Implementation Functional Simulation", "Run Post-Implementation Timing Simulation"])) + "</div>"
W["s_run"] = main(PM, sources(sel=3, **N2) + props() + editor("tb.v", TB0) + results(runs()), hot="Run Simulation", over=pop())
SB = "<b>Simulation</b> - Behavioral Simulation - Functional - sim_1 - tb"
def sim(wv, names=("Untitled 1",), on=0, scope=0, obj=None, tcl=("run 1000ns", "INFO: [USF-XSim-97] XSim simulation ran for 1000ns"), over="", src=None, big=0):
    sc = table(["Name", "Design Unit", "Block Type"], [["&#9662; tb", "tb", "Verilog Module"], ["<span style='padding-left:22px'>uut</span>", "blink", "Verilog Module"], ["glbl", "glbl", "Verilog Module"]], scope)
    ob = table(["Name", "Value", "Data Type"], obj or [["clk", "0", "Logic"], ["led", "0", "Logic"]])
    tools = f"<div class=a style='left:760px;top:78px;height:40px;line-height:40px;border-left:1px solid #ccd;padding-left:8px'>{ic('restart')}{ic('runall')}{ic('runfor')}<span class=in style='width:80px'>1000</span> <span class=in style='width:70px'>ns &#9662;</span> {ic('stop')}{ic('ref')}</div>"
    a = "" if big else pane(283, 161, 470, 300, ["Scope", "Sources"], sc, tb="search col exp") + pane(283, 461, 470, 320, ["Objects"], ob, tb="search")
    x = 283 if big else 753; tl = "<div style='padding:8px 16px;line-height:30px' class=code>" + "\n".join(E(t) for t in tcl) + "</div><div class='a dim' style='left:12px;right:12px;bottom:8px;border:1px solid #cfd5dd;padding:4px 12px'>Type a Tcl command here</div>"
    return main(SB, a + pane(x, 161, 1920 - x, 720 if big else 620, list(names), wv, on, tb="search save zin zout fit left right trig plus" if not src else "search save undo redo scis copy") + results(tl, on=0, names=["Tcl Console", "Messages", "Log"], y=881 if big else 781, h=199 if big else 299), on="Simulation", layout="Default Layout", over=tools + over)
R = [("clk", clk, None, "0"), ("led", led, None, "0")]; Rc = R + [("count[3:0]", cnt, "u", "4")]
WW = 1167
W["s_w0"] = sim(wave(R, 995, 1000, WW, cur=1000, tick=1))
W["s_w1"] = sim(wave(R, 0, 1000, WW, cur=1000))
menu = "<div class='a dlg' style='left:520px;top:300px;width:330px;padding:6px 0;line-height:38px'>" + "".join(f"<div style='padding-left:22px;{'background:#dcebff' if i == 0 else ''}'>{t}</div>" for i, t in enumerate(["Add to Wave Window", "Go to Source Code", "Log to Wave Database"])) + "</div>"
OB = [["clk", "0", "Logic"], ["led", "0", "Logic"], ["count[3:0]", "4", "Array"], ["N", "4", "Array"]]
W["s_sc"] = sim(wave(R, 0, 1000, WW, cur=1000), scope=1, obj=OB, over=menu)
T3 = ("restart", "run 1000ns")
W["s_c0"] = sim(wave(R + [("count[3:0]", cnt, "h", "4")], 0, 400, WW, cur=230), scope=1, obj=OB, tcl=T3)
W["s_c1"] = sim(wave(Rc, 0, 400, WW, cur=230), scope=1, obj=OB, tcl=T3)
rad = "<div class='a dlg' style='left:930px;top:360px;width:260px;padding:6px 0;line-height:36px'>" + "".join(f"<div style='padding-left:22px;{'background:#dcebff' if t[:5] == 'Radix' else ''}'>{t}</div>" for t in ["Rename", "Waveform Style &#9656;", "Signal Color &#9656;", "Radix &#9656;", "New Group", "New Divider"]) + "</div><div class='a dlg' style='left:1190px;top:470px;width:260px;padding:6px 0;line-height:36px'>" + "".join(f"<div style='padding-left:22px;{'background:#dcebff' if t[:3] == 'Uns' else ''}'>{t}</div>" for t in ["Default", "Binary", "Hexadecimal", "Unsigned Decimal", "Signed Decimal"]) + "</div>"
W["s_rad"] = sim(wave(R + [("count[3:0]", cnt, "h", "4")], 0, 400, WW, cur=230, sel="count[3:0]"), scope=1, obj=OB, tcl=T3, over=rad)
W["s_m1"] = sim(wave(Rc, 0, 400, WW, cur=235, marks=[(75, "#59b7ff")]), scope=1, obj=OB, tcl=T3)
W["s_z"] = sim(wave(Rc, 60, 100, WW, cur=75), scope=1, obj=OB, tcl=T3)
W["s_tb1"] = sim(code(TB), names=("Untitled 1", "tb.v"), on=1, src=1, tcl=T3)
W["s_ok"] = sim(wave(Rc, 0, 400, WW, cur=76), scope=1, obj=OB, tcl=("relaunch_sim", "OK, led = 1 at 76000 ps", "INFO: [USF-XSim-97] XSim simulation ran for 1000ns"))
W["s_bad"] = sim(code(BN.replace("assign led = count[N-1];", "assign led = count[N-2];"), mark=11), names=("Untitled 1", "blink.v"), on=1, src=1, tcl=("relaunch_sim", "WRONG, led = 0", "INFO: [USF-XSim-97] XSim simulation ran for 1000ns"))
X_ = [(0, "x")]; W["s_x"] = sim(wave([("clk", clk, None, "0"), ("led", X_, None, "X"), ("count[3:0]", [(0, "xxxx")], "u", "X")], 0, 400, WW, cur=230), scope=1, obj=[["clk", "0", "Logic"], ["led", "X", "Logic"], ["count[3:0]", "X", "Array"], ["N", "4", "Array"]], tcl=T3)
