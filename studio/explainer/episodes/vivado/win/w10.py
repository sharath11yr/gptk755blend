"windows of part 10: ILA and VIO, measuring inside the running chip"
from win import *; from w1 import cb, rd, PM
from w9 import mb, ipd, src, f, EMP, catw, MSY
from w7 import tcl, CON
W = {}
W["l_cat"] = catw([(0, 1, "dir", "Vivado Repository"), (1, 1, "dir", "Debug &amp; Verification"), (2, 1, "dir", "Debug"), (3, None, "#c98a00", "IBERT 7 Series GTP"), (3, None, "#c98a00", "<b>ILA (Integrated Logic Analyzer)</b>", 1), (3, None, "#c98a00", "JTAG to AXI Master"), (3, None, "#c98a00", "VIO (Virtual Input/Output)")], "", ip=2)
IS = (["clk", "probe0[0:0]", "probe1[7:0]", "probe2[19:0]", "probe3[0:0]"], [])
o2 = lambda b: mb(main(PM, src(2) + props() + editor("player.v", "module player (") + EMP, over=b))
W["l_i1"] = o2(ipd("ILA (Integrated Logic Analyzer)", "6.2", "ila_0", ["General Options", "Probe_Ports(0..3)"], 0, "<b>Monitor Type</b><br>" + rd("Native", 1) + rd("AXI") + f("Number of Probes", "4", 120, 1) + f("Sample Data Depth", "1024 &#9662;", 160) + f("Input Pipe Stages", "0 &#9662;", 120) + cb("Capture Control", 1) + cb("Advanced Trigger", 0), IS))
W["l_i2"] = o2(ipd("ILA (Integrated Logic Analyzer)", "6.2", "ila_0", ["General Options", "Probe_Ports(0..3)"], 1, table(["Probe Port", "Probe Width", "Number of Comparators", "Probe Trigger or Data"], [["PROBE0", "<b>1</b>", "2", "Data and Trigger"], ["PROBE1", "<b>8</b>", "2", "Data and Trigger"], ["PROBE2", "<b>20</b>", "2", "Data and Trigger"], ["PROBE3", "<b>1</b>", "2", "Data and Trigger"]], None, "font-size:19px;line-height:42px"), IS))
CO = """  player logic1 (
    .clk50(clk50), .lock(lock), .btn(btn),
    .addr(addr), .note(note), .spk(spk), .play(play));

  // the eye inside the chip
  ila_0 eye (
    .clk   (clk50),
    .probe0(play),    //  1 bit
    .probe1(addr),    //  8 bits
    .probe2(note),    // 20 bits
    .probe3(spk));    //  1 bit
endmodule"""
W["l_code"] = mb(main(PM, src(hier=1) + props() + editor("music.v", CO, first=16) + EMP))
def wv(sig, n=24, W_=1020, x0=300, mark=None, t0=500, rh=46):
    dx = (W_ - x0 - 14) / n; o = f"<rect width={W_} height={len(sig) * rh + 64} fill='#fff'/>"
    for i in range(0, n + 1, 4): o += f"<text x={x0 + i * dx:.0f} y=20 font-size=16 fill='#667' text-anchor=middle>{t0 + i}</text><path d='M{x0 + i * dx:.0f} 26V{len(sig) * rh + 50}' stroke='#e6eaef'/>"
    for r, (nm, v) in enumerate(sig):
        y = 40 + r * rh; o += f"<text x=14 y={y + 24} font-size=18 fill='#222'>{nm}</text>"
        if isinstance(v, str):
            p = "".join(f"{'M' if i == 0 else 'L'}{x0 + i * dx:.1f} {y + (4 if b == '1' else 30)}L{x0 + (i + 1) * dx:.1f} {y + (4 if b == '1' else 30)}" for i, b in enumerate(v)); o += f"<path d='{p}' fill=none stroke='#1f9d3a' stroke-width=2.6 />"
        else:
            for a, b, tx in v: xa, xb = x0 + a * dx, x0 + b * dx; o += f"<path d='M{xa:.1f} {y + 17}l6 -13H{xb - 6:.1f}l6 13l-6 13H{xa + 6:.1f}Z' fill='#eefaf0' stroke='#1f9d3a' stroke-width=2.2 /><text x={(xa + xb) / 2:.0f} y={y + 23} font-size=17 text-anchor=middle fill='#134d20'>{tx}</text>"
    if mark is not None: o += f"<path d='M{x0 + mark * dx:.1f} 24V{len(sig) * rh + 56}' stroke='#e02020' stroke-width=3 /><text x={x0 + mark * dx + 6:.0f} y={len(sig) * rh + 58} font-size=16 fill='#e02020'>trigger</text>"
    return f"<svg width={W_} height={len(sig) * rh + 64}>{o}</svg>"
S1_ = [("play", "0" * 12 + "1" * 12), ("addr[7:0]", [(0, 24, "0")]), ("note[19:0]", [(0, 24, "1baa1")]), ("spk", "0" * 24)]
S2_ = [("play", "1" * 24), ("addr[7:0]", [(0, 12, "1"), (12, 24, "2")]), ("note[19:0]", [(0, 13, "1baa1"), (13, 24, "17c8f")]), ("spk", "1" * 24)]
def dash(wave, trig, st="Idle", over="", cap=("ALWAYS", "1024", "512"), hw="ila", smp="0 of 1024"):
    ban = f"<b>HARDWARE MANAGER</b> - {CON}"
    rows = [["&#9662; localhost (1)", "Connected"], ["<span style='padding-left:22px'>&#9662; xilinx_tcf/Digilent/2103...</span>", "Open"], ["<span style='padding-left:44px'>&#9662; <b>xc7a35t_0</b></span>", "Programmed"], ["<span style='padding-left:66px'>XADC (System Monitor)</span>", ""], ["<span style='padding-left:66px'>hw_ila_1 (eye)</span>", st]] + ([["<span style='padding-left:66px'>hw_vio_1 (hand)</span>", "OK - Outputs Reset"]] if hw == "vio" else [])
    b = pane(283, 161, 560, 430, ["Hardware"], table(["Name", "Status"], rows, 5 if hw == "vio" else 4), tb="search col exp")
    b += pane(283, 591, 560, 489, ["ILA Core Properties"], f"<div style='padding:10px 16px;line-height:36px'><b>hw_ila_1</b><br>Name: eye<br>Device: xc7a35t_0<br>Core status: <b>{st}</b><br>Clock: clk50<br>Number of probes: 4</div>")
    if hw == "vio": b += pane(843, 161, 1077, 919, ["hw_ila_1", "hw_vios"], wave, on=1, tb="search col exp plus")
    else:
        b += pane(843, 161, 1077, 419, ["hw_ila_1", "hw_vios"], wave or "<div style='padding:70px;text-align:center' class=dim>No content</div>", tb="play play search zin zout fit")
        b += pane(843, 580, 538, 500, ["Settings - hw_ila_1", "Status"], f"<div style='padding:10px 16px;line-height:40px'><b>Trigger Mode Settings</b><br>{f('Trigger mode:', 'BASIC_ONLY &#9662;', 180, 0, 230)}<b>Capture Mode Settings</b><br>{f('Capture mode:', cap[0] + ' &#9662;', 180, 0, 230)}{f('Window data depth:', cap[1] + ' &#9662;', 180, 0, 230)}{f('Trigger position:', cap[2], 180, 0, 230)}<div>Capture status: &nbsp; {smp}</div></div>", tb="play -x")
        b += pane(1381, 580, 539, 500, ["Trigger Setup - hw_ila_1", "Capture Setup"], table(["Name", "Operator", "Radix", "Value"], trig, 0 if trig else None, "font-size:18px;line-height:38px") if trig else "<div style='padding:70px 20px;text-align:center' class=dim>Press the + button to add probes</div>", tb="plus -x bit")
    return mb(main(ban, b, on="Program and Debug", sub={"Open Hardware Manager": ["Open Target", "Program Device", "Add Configuration Memory"]}, short=("IP Integrator", "Simulation", "RTL Analysis"), over=over))
W["l_d0"] = dash("", None)
W["l_d1"] = dash("", [["play", "==", "[B]", "<b>R</b> (0-to-1 transition)"]])
W["l_d2"] = dash("", [["play", "==", "[B]", "<b>R</b> (0-to-1 transition)"]], "Waiting for Trigger", smp="512 of 1024")
W["l_d3"] = dash(wv(S1_, mark=12), [["play", "==", "[B]", "<b>R</b> (0-to-1 transition)"]], smp="1024 of 1024")
W["l_d4"] = dash(wv(S2_, mark=12), [["addr[7:0]", "==", "[U]", "<b>2</b>"]], smp="1024 of 1024")
P = """  // every note only once: look, when the address changes
  reg [7:0] old;
  always @(posedge clk50) old <= addr;
  wire step = (addr != old);"""
S3_ = [("addr[7:0]", [(i, i + 1, str(i + 1)) for i in range(8)]), ("note[19:0]", [(i, i + 1, t) for i, t in enumerate(["1baa1", "1baa1", "17c8f", "17c8f", "16ef8", "16ef8", "37c8f", "18bd0"])])]
W["l_cap"] = dash(wv(S3_, n=8, t0=0), [["step", "==", "[B]", "<b>1</b>"]], cap=("BASIC", "1024", "0"), smp="43 of 1024").replace("Trigger Setup - hw_ila_1", "Capture Setup - hw_ila_1").replace(">Capture Setup<", ">Trigger Setup<").replace("Number of probes: 4", "Number of probes: 5")
vr = lambda k: table(["Name", "Value", "Activity", "Direction", "VIO"], [["lock", "<span style='color:#1f9d3a'>&#9679;</span> [B] 1", "", "Input", "hw_vio_1"], ["addr[7:0]", "[U] 17", "<b style='color:#1f9d3a'>&#8597;</b>", "Input", "hw_vio_1"], ["start", f"<span class='btn {'go' if k else ''}' style='line-height:26px;padding:0 18px'>{k}</span>", "", "Output", "hw_vio_1"]], 2, "font-size:21px;line-height:48px")
W["l_vio"] = dash(vr(1), None, hw="vio")
W["l_no"] = dash("", None, over="").replace("hw_ila_1 (eye)", "<i>no debug cores</i>").replace("ILA Core Properties", "Messages").replace("<b>hw_ila_1</b><br>Name: eye<br>Device: xc7a35t_0<br>Core status: <b>Idle</b><br>Clock: clk50<br>Number of probes: 4", "<b style='color:#b36b00'>WARNING: [Labtools]</b> The debug hub core was not detected.<br>1. Make sure the clock connected to the debug hub is a free running clock and is active.")

from w7 import T, GO, P0, hwm
W["l_pg"] = hwm(T("Not programmed"), CON, GO, P0(0), over=dlg("Program Device", 1000, 460, "<div style='padding:22px 30px;line-height:50px'>Select a bitstream programming file and download it to your hardware device.<br><span style='display:inline-block;width:210px'>Bitstream file:</span><span class='in' style='width:700px'>C:/fpga/music/music.runs/impl_1/music.bit</span><br><span style='display:inline-block;width:210px'>Debug probes file:</span><span class='in f' style='width:700px'>C:/fpga/music/music.runs/impl_1/music.ltx</span><br>" + cb("Enable end of startup check", 1) + "</div>", ("Cancel", "*Program")))
W["l_pg"] = mb(W["l_pg"])
W["l_stp"] = mb(main(PM, src(hier=1) + props() + editor("music.v", P + "\n\n  ila_0 eye (\n    .clk   (clk50),\n    .probe0(play),\n    .probe1(addr),\n    .probe2(note),\n    .probe3(spk),\n    .probe4(step));", first=19) + EMP))
W["l_vc"] = mb(main(PM, src(hier=1) + props() + editor("music.v", "  wire start;\n\n  vio_0 hand (\n    .clk       (clk50),\n    .probe_in0 (lock),\n    .probe_in1 (addr),\n    .probe_out0(start));\n\n  // finger or computer: both may start the song\n  wire go = btn | start;", first=30) + EMP))
