"windows of part 7: bitstream, hardware manager, flash"
from win import *; from w1 import cb, rd, PM
from w4 import S1, row, done, RD, IN, msgs
from w6 import base, S2, src6
W = {}
PIC = dict(i="route_design Complete!", iv=S2)
DN = dict(i="write_bitstream Complete!", iv=S2)
W["h_gen"] = base(**PIC, hot="Generate Bitstream", over=dlg("Launch Runs", 760, 430, "<div style='padding:22px 30px'>Launch the selected synthesis or implementation runs.<div style='height:20px'></div>" + row("Launch directory:", "&lt;Default Launch Directory&gt;") + "<b>Options</b><div style='height:12px'></div>" + rd("Launch runs on local host: &nbsp; Number of jobs: <span class=in style='width:80px'>4 &#9662;</span>", 1) + "</div>", ("Cancel", "*OK")))
W["h_done"] = base(**DN, over=dlg("Bitstream Generation Completed", 640, 460, f"<div style='padding:22px 34px;line-height:46px'>{ic('check', 26)} Bitstream Generation successfully completed.<br><b>Next</b><br>" + rd("View Reports") + rd("Open Hardware Manager", 1) + rd("Generate Memory Configuration File") + "</div>", ("Cancel", "*OK")))
def hwm(rows, stat="", link="", prop=None, over="", bot=None, lay="Default Layout"):
    ban = "<b>HARDWARE MANAGER</b> - " + stat
    bar = f"<div class=a style='left:283px;top:161px;width:1637px;height:40px;background:#e2f3df;border-bottom:1px solid #b8d8b2;line-height:40px;padding-left:16px;font-size:18px'>{link}</div>"
    hw = pane(283, 202, 640, 330, ["Hardware"], table(["Name", "Status"], [[f"<span style='padding-left:{a * 26}px'>{n}</span>", s] for a, n, s in rows]) if rows else "<div style='padding:60px 20px;text-align:center' class=dim>No content</div>", tb="search col exp")
    pr = pane(283, 532, 640, 249, ["Hardware Device Properties"], prop or "<div style='padding:50px 20px;color:#8a919b;text-align:center'>Select an object to see properties</div>")
    wk = pane(923, 202, 997, 579, ["blink.v"], code("module blink #(parameter N = 27) (\n  input  clk,\n  output led\n);\n  reg [N-1:0] count = 0;\n\n  always @(posedge clk)\n    count <= count + 1;\n\n  assign led = count[N-1];\nendmodule"), tb="search -save undo redo scis copy")
    return main(ban, bar + hw + pr + wk + (bot or results("<div class=code style='padding:8px 16px;line-height:29px'><div>open_hw_manager</div></div>", on=0)), on="Program and Debug", sub={"Open Hardware Manager": ["Open Target", "Program Device", "Add Configuration Memory"]}, short=("IP Integrator", "Simulation", "RTL Analysis"), over=over, layout=lay)
tcl = lambda *L: results("<div class=code style='padding:8px 16px;line-height:29px'>" + "".join(f"<div>{E(x)}</div>" for x in L) + "</div>", on=0)
pop = lambda x, y, w, L, s=0: f"<div class='a dlg' style='left:{x}px;top:{y}px;width:{w}px;padding:6px 0;line-height:40px'>" + "".join(f"<div style='padding-left:22px;{'background:#dcebff' if i == s else ''}'>{t}</div>" for i, t in enumerate(L)) + "</div>"
NO = "No hardware target is open. &nbsp; <span class=lk>Open target</span>"
W["h_0"] = hwm([], "unconnected", NO)
W["h_1"] = hwm([], "unconnected", NO, over=pop(560, 200, 300, ["Auto Connect", "Recent Targets &#9656;", "Available Targets on Server &#9656;", "Open New Target..."]))
T = lambda st: [(0, "&#9662; localhost (1)", "Connected"), (1, "&#9662; xilinx_tcf/Digilent/2103...", "Open"), (2, "&#9662; <b>xc7a35t_0</b> (1)", st), (3, "XADC (System Monitor)", "")]
GO = "There are no debug cores. &nbsp; <span class=lk>Program device</span> &nbsp;&nbsp; <span class=lk>Refresh device</span>"
CON = "localhost/xilinx_tcf/Digilent/2103..."
P0 = lambda d: f"<div style='padding:8px 16px;line-height:32px'><b>xc7a35t_0</b><br>Part: &nbsp; xc7a35t<br>DONE: &nbsp; <b>{d}</b></div>"
W["h_2"] = hwm(T("Not programmed"), CON, GO, P0(0), bot=tcl("open_hw_manager", "connect_hw_server", "open_hw_target"))
pd = dlg("Program Device", 1000, 460, "<div style='padding:22px 30px;line-height:50px'>Select a bitstream programming file and download it to your hardware device.<br><span style='display:inline-block;width:210px'>Bitstream file:</span><span class='in f' style='width:700px'>C:/fpga/blink/blink.runs/impl_1/blink.bit</span><br><span style='display:inline-block;width:210px'>Debug probes file:</span><span class=in style='width:700px'></span><br>" + cb("Enable end of startup check", 1) + "</div>", ("Cancel", "*Program"))
W["h_3"] = hwm(T("Not programmed"), CON, GO, P0(0), over=pd)
W["h_4"] = hwm(T("Not programmed"), CON, GO, P0(0), over=dlg("Program Device", 700, 260, "<div style='padding:34px 34px'>Programming the device...<div style='margin-top:26px;height:28px;border:1px solid #9aa4b0'><div style='height:26px;width:63%;background:#2f7de1'></div></div><div style='margin-top:14px;text-align:center'>63%</div></div>"))
W["h_5"] = hwm(T("Programmed"), CON, GO, P0(1), bot=tcl("program_hw_devices [get_hw_devices xc7a35t_0]", "INFO: End of startup status: HIGH"))
W["h_no"] = hwm([(0, "localhost (0)", "Connected")], "localhost", NO, bot=results(msgs([(RD, "No hardware targets exist on the server [localhost]. Check that the cable is plugged in and the board is switched on.")], [("Error", RD, 1)]), on=1))
W["h_bad"] = hwm(T("Not programmed"), CON, GO, P0(0), bot=results(msgs([(RD, "The bitstream was made for part xc7a100t, but the device is xc7a35t.")], [("Error", RD, 1)]), on=1))
XC = """## speed of loading from the flash
set_property BITSTREAM.CONFIG.SPI_BUSWIDTH 4 [current_design]
set_property BITSTREAM.CONFIG.CONFIGRATE 33 [current_design]
set_property BITSTREAM.GENERAL.COMPRESS TRUE [current_design]
set_property CFGBVS VCCO [current_design]
set_property CONFIG_VOLTAGE 3.3 [current_design]"""
W["h_xdc"] = main(PM, src6(sel=2) + props() + editor("arty.xdc", XC, lang="t", first=7) + results(runs(s="synth_design Complete!", sv=S1, **DN)))
f = lambda k, v, w=640, on=0: f"<span style='display:inline-block;width:230px'>{k}</span><span class='in{' f' if on else ''}' style='width:{w}px'>{v}</span><br>"
W["h_mcs"] = base(**DN, over=dlg("Write Memory Configuration File", 1000, 640, "<div style='padding:20px 30px;line-height:50px'>Create a file for the flash memory.<br>" + f("Format:", "MCS &#9662;", 200) + f("Custom memory size (MB):", "16", 200) + f("Filename:", "C:/fpga/blink/blink.mcs", on=1) + "<b>Options</b><br>" + f("Interface:", "SPIx4 &#9662;", 200) + cb("Load bitstream files", 1) + f("Start address:", "00000000", 200) + f("Bitfile:", "C:/fpga/blink/blink.runs/impl_1/blink.bit") + "</div>", ("Cancel", "*OK")))
FL = [["s25fl128l-spi-x1_x2_x4", "Infineon", "128", "spi"], ["s25fl128sxxxxxx0-spi-x1_x2_x4", "Infineon", "128", "spi"], ["s25fl128sxxxxxx1-spi-x1_x2_x4", "Infineon", "128", "spi"]]
W["h_add"] = hwm(T("Programmed"), CON, GO, P0(1), over=dlg("Add Configuration Memory Device", 1100, 620, "<div style='padding:20px 30px'>Choose the memory, that sits on your board.<div style='height:20px'></div>Search: <span class='in f' style='width:320px'>s25fl128</span><div style='height:20px'></div>" + table(["Name", "Manufacturer", "Density (Mb)", "Type"], FL, 1, "font-size:20px;line-height:36px") + "</div>", ("Cancel", "*OK")))
W["h_pm"] = hwm(T("Programmed") + [(3, "s25fl128sxxxxxx0-spi-x1_x2_x4", "")], CON, GO, P0(1), over=dlg("Program Configuration Memory Device", 1000, 600, "<div style='padding:20px 30px;line-height:48px'>" + f("Memory Device:", "s25fl128sxxxxxx0-spi-x1_x2_x4") + f("Configuration file:", "C:/fpga/blink/blink.mcs", on=1) + f("State of non-config pins:", "Pull-none &#9662;", 260) + "<b>Program Operations</b><br>" + cb("Erase", 1) + cb("Blank Check", 0) + cb("Program", 1) + cb("Verify", 1) + "</div>", ("Cancel", "-Apply", "*OK")))
