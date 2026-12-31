"windows of part 9: IP catalog, clocking wizard, block memory, FIFO; the music box out of ready parts"
from win import *; from w1 import cb, rd, PM
from w4 import S1, done, row
from w6 import runs, results
W = {}
mb = lambda h: h.replace("blink - [C:/fpga/blink/blink.xpr]", "music - [C:/fpga/music/music.xpr]").replace("</b> - blink", "</b> - music")
EMP = results(runs())
TOP = """module music (
  input  clk,    // 100 MHz, ball E3
  input  btn,    // button 0, ball D9
  output spk     // buzzer, ball G13
);
  wire clk50, lock;
  wire [7:0]  addr;
  wire [19:0] note;
  clk_wiz_0 clock (
    .clk_in1(clk), .clk_out1(clk50), .locked(lock));

  blk_mem_gen_0 song (
    .clka(clk50), .addra(addr), .douta(note));

  player logic1 (
    .clk50(clk50), .lock(lock), .btn(btn),
    .addr(addr), .note(note), .spk(spk));
endmodule"""
def src(ip=2, hier=0, sel=None, sim=1):
    B, Y = "#1a7fb5", "#c98a00"
    if hier: r = [(0, 1, "dir", "Design Sources <span class=dim>(1)</span>"), (1, 1, B, "<b>music (music.v)</b> <span class=dim>(3)</span>", sel == 1), (2, 0, Y, "clock : clk_wiz_0 (clk_wiz_0.xci)", sel == 2), (2, 0, Y, "song : blk_mem_gen_0 (blk_mem_gen_0.xci)", sel == 3), (2, None, B, "logic1 : player (player.v)", sel == 4), (0, 1, "dir", "Constraints <span class=dim>(1)</span>"), (1, None, Y, "arty.xdc (target)")]
    else: r = [(0, 1, "dir", f"Design Sources <span class=dim>({1 + ip})</span>"), (1, None, B, "<b>player (player.v)</b>")] + ([(1, 0, Y, "clk_wiz_0 (clk_wiz_0.xci)")] if ip > 0 else []) + ([(1, 0, Y, "blk_mem_gen_0 (blk_mem_gen_0.xci)")] if ip > 1 else []) + [(0, 1, "dir", "Constraints <span class=dim>(1)</span>"), (1, None, Y, "arty.xdc (target)")]
    return pane(283, 161, 560, 430, ["Sources"], tree(r), tb="search col exp plus", ft=["Hierarchy", "IP Sources", "Libraries"])
def cat(rows, q="", hot=None):
    body = f"<div class=a style='left:0;right:0;top:0;padding:10px 18px'>Search: <span class='in{' f' if q else ''}' style='width:360px'>{q}</span><div style='height:12px'></div>" + tree(rows) + "</div>"
    return body
def catw(rows, q="", **k): return mb(main(PM, src(k.pop("ip", 0)) + props() + pane(843, 161, 1077, 620, ["Project Summary", "IP Catalog"], "<div style='position:relative'>" + cat(rows, q) + "</div>", on=1, tb="search col exp -gear") + EMP, hot="IP Catalog", **k))
CA = [(0, 1, "dir", "Vivado Repository")] + [(1, 0, "dir", t) for t in ["AXI Infrastructure", "BaseIP", "Basic Elements", "Communication &amp; Networking", "Debug &amp; Verification", "Digital Signal Processing", "Embedded Processing", "FPGA Features and Design", "Math Functions", "Memories &amp; Storage Elements", "Video &amp; Image Processing"]]
W["c_cat"] = catw(CA)
W["c_s1"] = catw([(0, 1, "dir", "Vivado Repository"), (1, 1, "dir", "FPGA Features and Design"), (2, 1, "dir", "Clocking"), (3, None, "#c98a00", "<b>Clocking Wizard</b>", 1)], "clocking")
def ipd(name, ver, comp, tabs, on, body, sym, h=840):
    tb = "".join(f"<span style='display:inline-block;padding:0 16px;line-height:40px;{'border-bottom:3px solid #2f7de1;font-weight:700' if i == on else ''}'>{t}</span>" for i, t in enumerate(tabs))
    pi = "".join(f"<text x=20 y={96 + i * 46} font-size=19 fill='#333'>{t}</text><path d='M150 {90 + i * 46}h50' stroke='#3f9b3f' stroke-width=3 />" for i, t in enumerate(sym[0])) + "".join(f"<text x=480 y={96 + i * 46} font-size=19 fill='#333'>{t}</text><path d='M420 {90 + i * 46}h50' stroke='#3f9b3f' stroke-width=3 />" for i, t in enumerate(sym[1]))
    svg = f"<svg width=600 height=420><rect x=200 y=50 width=220 height={max(len(sym[0]), len(sym[1])) * 46 + 40} fill='#eef4fb' stroke='#2f6fb5' stroke-width=2.4 rx=6 /><text x=310 y=38 font-size=19 text-anchor=middle fill='#1a4f8a'>{comp}</text>{pi}</svg>"
    return dlg("Customize IP", 1600, h, f"<div style='padding:8px 26px;font-size:24px'><b>{name}</b> <span class=dim style='font-size:18px'>({ver})</span></div><div class=a style='left:20px;top:110px;width:600px'><b>IP Symbol</b>{svg}</div><div class=a style='left:640px;top:104px;right:24px;bottom:84px;border:1px solid #dfe3e8'><div style='padding:10px 16px'>Component Name: <span class=in style='width:380px'>{comp}</span></div><div style='border-bottom:1px solid #dfe3e8'>{tb}</div><div style='padding:18px 20px;line-height:46px'>{body}</div></div>", ("Cancel", "*OK"))
f = lambda k, v, w=220, on=0, l=300: f"<span style='display:inline-block;width:{l}px'>{k}</span><span class='in{' f' if on else ''}' style='width:{w}px'>{v}</span><br>"
CT = ["Clocking Options", "Output Clocks", "MMCM Settings", "Summary"]
CSY = (["reset", "clk_in1"], ["clk_out1", "locked"])
ow = lambda b, ip=0: mb(main(PM, src(ip) + props() + editor("player.v", "module player (") + EMP, over=b))
W["c_ck1"] = ow(ipd("Clocking Wizard", "6.0", "clk_wiz_0", CT, 0, "<b>Primitive</b><br>" + rd("MMCM", 1) + rd("PLL") + "<b>Input Clock Information</b><br>" + table(["Input Clock", "Port Name", "Input Frequency (MHz)", "Source"], [["Primary", "clk_in1", "<b>100.000</b>", "Single ended clock capable pin"]], None, "font-size:19px;line-height:38px"), CSY))
W["c_ck2"] = ow(ipd("Clocking Wizard", "6.0", "clk_wiz_0", CT, 1, table(["Output Clock", "Port Name", "Requested (MHz)", "Actual (MHz)", "Phase"], [["<span class='cb on'></span> clk_out1", "clk_out1", "<b>50.000</b>", "50.00000", "0.000"], ["<span class='cb'></span> clk_out2", "clk_out2", "100.000", "N/A", "0.000"], ["<span class='cb'></span> clk_out3", "clk_out3", "100.000", "N/A", "0.000"]], 0, "font-size:19px;line-height:38px") + "<div style='height:16px'></div><b>Enable Optional Inputs / Outputs</b><br>" + cb("reset", 0) + cb("locked", 1), (["clk_in1"], ["clk_out1", "locked"])))
W["c_ck3"] = ow(ipd("Clocking Wizard", "6.0", "clk_wiz_0", CT, 2, f("CLKFBOUT_MULT_F", "10.000") + f("DIVCLK_DIVIDE", "1") + f("CLKOUT0_DIVIDE_F", "20.000") + "<div style='margin-top:10px'>VCO frequency: 100 x 10 / 1 = <b>1000.000 MHz</b><br>clk_out1: 1000 / 20 = <b>50.000 MHz</b></div>", (["clk_in1"], ["clk_out1", "locked"])))
W["c_gen"] = ow(dlg("Generate Output Products", 700, 640, "<div style='padding:20px 30px;line-height:42px'>The following output products will be generated.<br><b>Preview</b><div style='border:1px solid #ccd2d9;padding:6px 14px'>&#9662; clk_wiz_0.xci (OOC per IP)<br>&nbsp;&nbsp;&nbsp; Instantiation Template<br>&nbsp;&nbsp;&nbsp; Synthesized Checkpoint (.dcp)<br>&nbsp;&nbsp;&nbsp; Behavioral Simulation</div><b>Synthesis Options</b><br>" + rd("Global") + rd("Out of context per IP", 1) + "</div>", ("*Generate", "Skip")), 1)
COE = "memory_initialization_radix=16;\nmemory_initialization_vector=\n1baa1,\n1baa1,\n17c8f,\n17c8f,\n16ef8,\n16ef8,\n37c8f,\n18bd0,\n18bd0,\n19420,\n19420,\n1a645,\n1a645,\n3baa1,\n00000;"
W["c_coe"] = mb(main(PM, src(1) + props() + editor("song.coe", COE, lang="t") + EMP))
MT = ["Basic", "Port A Options", "Other Options", "Summary"]; MSY = (["addra[7:0]", "clka"], ["douta[19:0]"])
bm = lambda on, b: ow(ipd("Block Memory Generator", "8.4", "blk_mem_gen_0", MT, on, b, MSY), 1)
W["c_m1"] = bm(0, f("Interface Type:", "Native &#9662;", 260) + f("Memory Type:", "Single Port ROM &#9662;", 320, 1) + "<div style='color:#667;font-size:18px;line-height:32px;margin-top:10px'>Single Port RAM &nbsp; one door, read and write<br>Simple Dual Port RAM &nbsp; one door to write, one to read<br>True Dual Port RAM &nbsp; two full doors<br>Single Port ROM &nbsp; only reading</div>")
W["c_m2"] = bm(1, f("Port A Width:", "20", 160) + f("Port A Depth:", "256", 160) + f("Enable Port Type:", "Always Enabled &#9662;", 300) + "<b>Port A Optional Output Registers</b><br>" + cb("Primitives Output Register", 0) + cb("Core Output Register", 0))
W["c_m3"] = bm(2, "<b>Memory Initialization</b><br>" + cb("Load Init File", 1) + f("Coe File:", "C:/fpga/music/song.coe", 420, 1, 130) + cb("Fill Remaining Memory Locations", 0))
W["c_m4"] = bm(3, "<b>Information</b><br>Memory Type: Single Port ROM<br>Block RAM resource(s) (18K BRAMs): <b>1</b><br>Block RAM resource(s) (36K BRAMs): 0<br>Total Port A Read Latency: <b>1 Clock Cycle(s)</b><br>Address Width A: 8")
VEO = "//----------- Begin Cut here for INSTANTIATION Template ---// INST_TAG\n\nclk_wiz_0 instance_name\n (\n  // Clock out ports\n  .clk_out1(clk_out1),     // output clk_out1\n  // Status and control signals\n  .locked(locked),         // output locked\n // Clock in ports\n  .clk_in1(clk_in1)        // input clk_in1\n);\n\n// INST_TAG_END ------ End INSTANTIATION Template ---------"
ipsrc = pane(283, 161, 560, 430, ["Sources"], tree([(0, 1, "dir", "IP <span class=dim>(2)</span>"), (1, 0, "#c98a00", "blk_mem_gen_0"), (1, 1, "#c98a00", "clk_wiz_0"), (2, 1, "dir", "Instantiation Template"), (3, None, "#1a7fb5", "clk_wiz_0.vho"), (3, None, "#1a7fb5", "clk_wiz_0.veo", 1), (2, 0, "dir", "Synthesis"), (2, 0, "dir", "Simulation")]), tb="search col exp plus", ft=["Hierarchy", "IP Sources", "Libraries"])
W["c_veo"] = mb(main(PM, ipsrc + props() + editor("clk_wiz_0.veo", VEO) + EMP))
W["c_top"] = mb(main(PM, src(hier=1, sel=1) + props() + editor("music.v", TOP) + EMP))
rr = lambda *R: results(table(["Name", "Constraints", "Status", "WNS", "WHS", "LUT", "FF", "BRAM", "DSP", "Elapsed"], R))
W["c_run"] = mb(main(PM, src(hier=1, sel=1) + props() + editor("music.v", TOP) + rr([OK_ + "synth_1", "constrs_1", "synth_design Complete!", "", "", "36", "55", "0.5", "0", "00:00:46"], ["<span style='padding-left:26px'>" + OK_ + "impl_1</span>", "constrs_1", "write_bitstream Complete!", "13.921", "0.137", "36", "55", "0.5", "0", "00:01:12"], ["&#9662; Out-of-Context Module Runs"] + [""] * 9, ["<span style='padding-left:26px'>" + OK_ + "clk_wiz_0_synth_1</span>", "clk_wiz_0", "synth_design Complete!", "", "", "0", "0", "0", "0", "00:00:31"], ["<span style='padding-left:26px'>" + OK_ + "blk_mem_gen_0_synth_1</span>", "blk_mem_gen_0", "synth_design Complete!", "", "", "0", "0", "0.5", "0", "00:00:38"])))
W["c_ff"] = ow(ipd("FIFO Generator", "13.2", "fifo_generator_0", ["Basic", "Native Ports", "Status Flags", "Data Counts", "Summary"], 0, f("Interface Type:", "Native &#9662;", 260) + f("Fifo Implementation:", "Independent Clocks Block RAM &#9662;", 420, 1) + f("Write Width:", "8", 160) + f("Write Depth:", "1024", 160) + f("Read Mode:", "Standard FIFO &#9662;", 260), (["wr_clk", "din[7:0]", "wr_en", "rd_clk", "rd_en"], ["full", "dout[7:0]", "empty"])), 2)
W["c_stat"] = mb(main(PM, src(hier=1) + props() + editor("music.v", TOP) + results(table(["Source File", "IP Status", "Recommendation", "IP Name", "Current Version", "Recommended Version"], [["clk_wiz_0", "Up-to-date", "No changes required", "Clocking Wizard", "6.0", "6.0"], ["blk_mem_gen_0", "<b style='color:#b36b00'>IP revision change</b>", "Upgrade IP", "Block Memory Generator", "8.4 (Rev. 9)", "8.4 (Rev. 10)"]], 1), on=4, names=["Tcl Console", "Messages", "Log", "Reports", "IP Status"])))
