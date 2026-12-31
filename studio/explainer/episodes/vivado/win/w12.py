"windows of part 12: Vitis (the program for our computer), ELF, MIG"
from win import *; from w1 import cb, rd, PM
from w9 import f, EMP
from w11 import dia, core, mc, blk, wire, port, menu
W = {}
T_ = "#00626b"
def vt(left, mid, bot="", over="", title="C:/fpga/software - Vitis Unified IDE 2026.2"):
    m = "".join(f"<span style='margin-right:26px'>{t}</span>" for t in "File Edit Selection View Go Terminal Vitis Help".split())
    return page(f"<div class=a style='inset:0;background:#fff'></div><div class=a style='left:0;top:0;width:1920px;height:44px;background:#0a0a0a;color:#eee;line-height:42px;font-size:18px;padding-left:64px'>{m}<span class=a style='right:30px;color:#9aa'>{title}</span></div><div class=a style='left:0;top:44px;width:62px;height:1000px;background:#f2f4f6;border-right:1px solid #d5dae0;text-align:center;line-height:70px;font-size:28px;color:#667'>&#8962;<br>&#9112;<br>&#8981;<br>&#9095;<br>&#9655;<br>&#9878;</div>"
      f"<div class=a style='left:63px;top:44px;width:437px;height:1000px;background:#fafbfc;border-right:1px solid #d5dae0'>{left}</div><div class=a style='left:501px;top:44px;width:1419px;height:{700 if bot else 1000}px;background:#fff'>{mid}</div>" + (f"<div class=a style='left:501px;top:744px;width:1419px;height:300px;border-top:1px solid #d5dae0;background:#fff'>{bot}</div>" if bot else "") + f"<div class=a style='left:0;top:1044px;width:1920px;height:36px;background:#2c3440'></div>" + over)
hd = lambda t: f"<div style='font-size:15px;letter-spacing:1px;color:#445;padding:14px 18px 6px'>{t}</div>"
vtabs = lambda n, on=0: "<div style='height:46px;background:#edf0f3;line-height:46px'>" + "".join(f"<span style='display:inline-block;padding:0 22px;{'background:#fff;font-weight:700' if i == on else 'color:#667'}'>{t} &#215;</span>" for i, t in enumerate(n)) + "</div>"
def comp(rows, flow=0, ok=(), hot=""):
    o = hd("VITIS COMPONENTS") + "<div style='line-height:34px'>" + "".join(f"<div style='padding-left:{16 + d * 24}px;{'background:#dff1f2' if s else ''}'>{t}</div>" for d, t, s in rows) + "</div>"
    if flow: o += f"<div class=a style='left:0;right:0;top:600px;border-top:1px solid #d5dae0'>{hd('FLOW')}<div style='padding:4px 20px;line-height:42px'>Component &nbsp;<span class='in' style='width:220px'>{flow} &#9662;</span><br>" + "".join(f"<div style='padding-left:14px;{'background:#dff1f2' if hot == t else ''}'>{i} &nbsp;{t} {'<b style=color:#1a8f3a>&#10004;</b>' if t in ok else ''}</div>" for i, t in [("&#9874;", "Build"), ("&#9655;", "Run"), ("&#128030;", "Debug")]) + "</div></div>"
    return o
WEL = vtabs(["Welcome"]) + "<div style='padding:50px 70px;font-size:22px;line-height:60px'><b style='font-size:34px'>Welcome to the Vitis Unified IDE</b><br><br><b>Embedded Development</b><br><a style='color:#00717a'>Create Platform Component</a><br><a style='color:#00717a'>Create Application Component</a><br><a style='color:#00717a'>Examples</a></div>"
W["s_wel"] = vt(comp([(0, "<span class=dim>no components yet</span>", 0)]), WEL)
def vd(t, steps, on, h, b, H=640):
    s = " &nbsp;&#8250;&nbsp; ".join(f"<b style='color:{'#00a0ad' if i == on else '#222'}'>{x}</b>" for i, x in enumerate(steps))
    return f"<div class='a shade'></div><div class=a style='left:360px;top:{(1080 - H) // 2}px;width:1200px;height:{H}px;background:#fff;box-shadow:0 14px 50px #0007'><div style='background:#3a3f50;color:#fff;line-height:50px;padding:0 24px;font-size:20px'>{t}<span class=a style='right:22px'>&#10005;</span></div><div style='padding:18px 28px;font-size:19px'>{s}</div><div style='border-top:1px solid #dde;padding:18px 28px;line-height:56px;font-size:20px'><b style='font-size:23px'>{h}</b><br>{b}</div><div class=a style='left:28px;right:28px;bottom:18px'><span class=btn>Cancel</span><span style='float:right'><span class=btn>Back</span><span class='btn' style='background:{T_};color:#fff'>Next</span></span></div></div>"
PS = ["Name and Location", "Flow", "OS and Processor", "Summary"]
W["s_p1"] = vt(comp([]), WEL, over=vd("Create Platform Component", PS, 1, "Select Platform Creation Flow", rd("Hardware Design (XSA)", 1) + f("", "C:/fpga/computer/design_1_wrapper.xsa", 700, 1, 60) + rd("Existing Platform")))
W["s_p2"] = vt(comp([]), WEL, over=vd("Create Platform Component", PS, 2, "Select Operating System and Processor", f("Operating system", "standalone &#9662;", 420, 1, 260) + f("Processor", "microblaze_riscv_0 &#9662;", 420, 1, 260) + f("Compiler", "gcc &#9662;", 420, 0, 260)))
ex = ["Empty Application (C)", "FreeRTOS Hello World", "Hello World", "Dhrystone", "lwIP Echo Server", "Memory Tests", "Peripheral Tests", "SREC SPI Bootloader"]
W["s_ex"] = vt(hd("EXAMPLES") + "<div style='line-height:38px'>" + "".join(f"<div style='padding-left:34px;{'background:#dff1f2' if t == 'Hello World' else ''}'>&#9878; &nbsp;{t}</div>" for t in ex) + "</div>", vtabs(["Welcome", "Hello World"], 1) + f"<div style='padding:40px 60px;font-size:21px;line-height:54px'><b style='font-size:30px'>Hello World</b> &nbsp; &nbsp; <span class=btn style='border-color:{T_}'>Create Application Component from Template</span><br>Let's say 'Hello World' in C.</div>")
TR = lambda s="": [(0, "&#9662; <b>hello</b> <span class=dim>[Application]</span>", 0), (1, "&#9656; Settings", 0), (1, "&#9656; Includes", 0), (1, "&#9662; Sources", 0), (2, "&#9662; src", 0), (3, "helloworld.c", s == "c"), (3, "lscript.ld", s == "l"), (1, ("&#9662; Output" if s == "o" else "&#9656; Output"), 0)] + ([(2, "hello.elf", 1)] if s == "o" else []) + [(0, "&#9656; <b>platform</b> <span class=dim>[Platform]</span>", 0)]
PRG = """#include "xparameters.h"
#include "xil_io.h"
#include "xil_printf.h"
#include "sleep.h"

#define LAMPS XPAR_AXI_GPIO_0_BASEADDR   // 0x40000000

int main() {
  int n = 0;
  while (1) {
    Xil_Out32(LAMPS, n);          // lamps
    xil_printf("n = %d\\r\\n", n);  // text to the PC
    n = n + 1;
    sleep(1);                     // one second
  }
}"""
def cc(src, sel=()):
    import re
    o = ""
    for i, l in enumerate(src.split("\n"), 1):
        a, c, d = l.partition("//"); a = E(a); a = re.sub(r"(&quot;.*?&quot;|\"[^\"]*\"|&lt;.*?&gt;)", r"<span style='color:#a31515'>\1</span>", a); a = re.sub(r"(#include|#define|\bint\b|\bwhile\b)", r"<span style='color:#7a1fa2'>\1</span>", a)
        o += f"<div class=cl style='white-space:pre;line-height:37px;{'background:#fff3c4' if i in sel else ''}'><span style='display:inline-block;width:60px;color:#9aa5b1;text-align:right;padding-right:22px'>{i}</span>{a}{f'<i style=color:#3f8f4f>{c + E(d)}</i>' if c else ''}</div>"
    return f"<div style='font-family:DejaVu Sans Mono,monospace;font-size:20px;padding-top:10px'>{o}</div>"
W["s_c"] = vt(comp(TR("c"), "hello"), vtabs(["Welcome", "helloworld.c"], 1) + cc(PRG))
LD = """MEMORY
{
  local_memory : ORIGIN = 0x50, LENGTH = 0xFFB0
}

.text  -> the commands
.data  -> numbers with a start value
.heap  -> _HEAP_SIZE  = 0x800
.stack -> _STACK_SIZE = 0x400"""
W["s_ld"] = vt(comp(TR("l"), "hello"), vtabs(["helloworld.c", "lscript.ld"], 1) + cc(LD))
OUT = vtabs(["OUTPUT", "PROBLEMS"]) + "<div style='font-family:DejaVu Sans Mono,monospace;font-size:18px;padding:12px 24px;line-height:36px'>[ 50%] Building C object CMakeFiles/hello.elf.dir/helloworld.c.obj<br>[100%] Linking C executable hello.elf<br>&nbsp; text &nbsp; &nbsp;data &nbsp; &nbsp; bss &nbsp; &nbsp; dec &nbsp; filename<br>&nbsp; 6184 &nbsp; &nbsp; 312 &nbsp; &nbsp;3104 &nbsp; &nbsp;9600 &nbsp; hello.elf<br><b style='color:#1a8f3a'>Build Finished successfully</b></div>"
W["s_bld"] = vt(comp(TR("o"), "hello", ("Build",), "Build"), vtabs(["Welcome", "helloworld.c"], 1) + cc("\n".join(PRG.split("\n")[:15])), OUT)
ser = lambda n: vtabs(["SERIAL MONITOR", "OUTPUT"]) + "<div style='padding:10px 24px;font-size:18px'>Port <span class=in style='width:150px'>COM4 &#9662;</span> &nbsp; Baud rate <span class='in f' style='width:120px'>9600 &#9662;</span> &nbsp; <span class=btn style='line-height:30px'>Stop Monitoring</span></div><div style='font-family:DejaVu Sans Mono,monospace;font-size:20px;padding:4px 26px;line-height:33px'>" + "<br>".join(f"n = {i}" for i in range(max(0, n - 4), n + 1)) + "</div>"
W["s_vrun"] = vt(comp(TR(), "hello", ("Build", "Run"), "Run"), vtabs(["Welcome", "helloworld.c"], 1) + cc("\n".join(PRG.split("\n")[:15])), ser(5))
dbg = hd("DEBUG") + "<div style='padding:4px 20px;font-size:26px;letter-spacing:14px;color:#1f6fd0'>&#9654;&#8631;&#8615;&#8613;&#8635;&#9632;</div>" + hd("VARIABLES") + "<div style='padding-left:30px;line-height:38px'>n = <b style='color:#c0392b'>5</b></div>" + hd("REGISTERS") + "<div style='padding-left:30px;line-height:36px;font-family:monospace'>pc = 0x000001a4<br>sp = 0x00000f80<br>a0 = 0x40000000<br>a1 = 0x00000005</div>" + hd("MEMORY INSPECTOR") + "<div style='padding-left:30px;line-height:36px;font-family:monospace'>40000000: 05 00 00 00</div>" + hd("BREAKPOINTS") + "<div style='padding-left:30px;line-height:36px'><span style='color:#e02020'>&#9679;</span> helloworld.c : 11</div>"
W["s_dbg"] = vt(dbg, vtabs(["helloworld.c"], 0) + cc(PRG, (11,)))
W["s_el1"] = dia(core(3), over=menu(330, 80, ["Report &#9656;", "Create and Package New IP...", "Create Interface Definition...", "Associate ELF Files...", "Generate Memory Configuration File...", "Compile Simulation Libraries...", "Run Tcl Script...", "Settings..."], 3))
W["s_el2"] = dia(core(3), over=dlg("Associate ELF Files", 1080, 480, "<div style='padding:20px 30px;line-height:44px'>Associate an ELF with an embedded processor instance.</div>" + table(["Design Sources / Processor", "Associated ELF File"], [["&#9662; design_1", ""], ["&nbsp; &nbsp; &nbsp;microblaze_riscv_0", "<b>hello.elf</b> &nbsp; <span class=in style='padding:0 12px'>...</span>"]], 1, "font-size:21px;line-height:52px"), ("Cancel", "*OK")))
def mig():
    o = wire([(330, 200), (450, 200)], 1) + wire([(690, 200), (790, 200)], 1) + port(795, 200, "ddr3_sdram", 1) + wire([(690, 260), (740, 260), (740, 480), (60, 480), (60, 250), (100, 250)], 0, None, 3)
    o += blk(100, 176, 230, 110, "microblaze_riscv_0", "with cache", ["+DEBUG", "", "Clk"], ["+M_AXI_DC"], logo="") + blk(450, 176, 240, 150, "mig_7series_0", "Memory Interface Generator", ["+S_AXI", "sys_clk_i", "clk_ref_i"], ["+DDR3", "", "", "ui_clk"][:1] + ["", "", "ui_clk"], hot=1)
    return o.replace("(740, 260)", "")
MG = blk(100, 176, 240, 110, "microblaze_riscv_0", "with cache", ["Clk"], ["+M_AXI_DC"]) + blk(470, 176, 250, 130, "mig_7series_0", "Memory Interface Generator", ["+S_AXI", "sys_clk_i", "clk_ref_i"], ["+DDR3", "ui_clk"], hot=1)
W["s_mig"] = dia(wire([(340, 200), (470, 200)], 1) + wire([(720, 200), (820, 200)], 1) + port(820, 200, "ddr3_sdram", 1) + wire([(720, 225), (770, 225), (770, 420), (50, 420), (50, 200), (100, 200)], 0, None, 3) + wire([(380, 520), (420, 520), (420, 225), (470, 225)]) + wire([(380, 545), (440, 545), (440, 250), (470, 250)]) + wire([(120, 520), (200, 520)]) + port(92, 520, "") + "<text x=60 y=500 font-size=17>sys_clock</text>" + blk(200, 496, 180, 80, "clk_wiz_0", "Clocking Wizard", ["clk_in1"], ["166.667", "200.000"]) + MG)
