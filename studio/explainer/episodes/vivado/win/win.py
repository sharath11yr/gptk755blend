"""Vivado windows, drawn new by us after the layout of the 2026 program (no copied pictures).
Every window is a small HTML page, 1920 x 1080. shots.py turns them into public/vivado/<name>.jpg."""
import html, re
E = lambda t: html.escape(str(t))
IC = dict(  # small line icons, 20 x 20
 search="<circle cx=9 cy=9 r=5.5 /><path d='M13 13 18 18'/>", col="<path d='M4 3h12M4 17h12M10 5v4m-2.5-2L10 9.500l2.500-2.500M10 15v-4m-2.500 2L10 10.500l2.500 2.500'/>", exp="<path d='M6 8l4-4 4 4M6 12l4 4 4-4'/>",
 plus="<path d='M10 3v14M3 10h14'/>", minus="<path d='M4 10h12'/>", gear="<circle cx=10 cy=10 r=3 /><circle cx=10 cy=10 r=6.500 stroke-dasharray='3 2.100'/>", save="<path d='M3 3h11l3 3v11H3zM6 3v5h7V3M6 17v-6h8v6'/>",
 undo="<path d='M4 9h9a4 4 0 010 8H8M4 9l4-4M4 9l4 4'/>", redo="<path d='M16 9H7a4 4 0 000 8h5M16 9l-4-4M16 9l-4 4'/>", folder="<path d='M2 5h6l2 2h8v10H2z'/>", play="<path d='M5 3l11 7-11 7z' stroke='#1fa01f'/>", bit="<path d='M4 3v14M8 3v14M13 9v8m-3-3 3 3 3-3' stroke='#1fa01f'/>",
 x="<path d='M4 4l12 12M16 4L4 16' stroke='#e03030'/>", zin="<circle cx=9 cy=9 r=5.500 /><path d='M13 13 18 18M6.500 9h5M9 6.500v5'/>", zout="<circle cx=9 cy=9 r=5.500 /><path d='M13 13 18 18M6.500 9h5'/>", fit="<path d='M3 7V3h4M13 3h4v4M17 13v4h-4M7 17H3v-4M7 7l6 6M13 7l-6 6'/>",
 restart="<path d='M4 3v14M16 3L7 10l9 7z'/>", runall="<path d='M5 3l11 7-11 7z' stroke='#1fa01f'/>", runfor="<path d='M3 4l7 6-7 6zM11 4l7 6-7 6z' stroke='#1fa01f'/>", stop="<rect x=4 y=4 width=12 height=12 fill='#e03030' stroke='none'/>", sigma="<path d='M15 5V3H5l6 7-6 7h10v-2'/>",
 filt="<path d='M3 4h14l-5.500 6v6l-3 1.500V10z'/>", ref="<path d='M16 10a6 6 0 11-2-4.500M16 2v4h-4'/>", left="<path d='M16 10H4m5-5-5 5 5 5'/>", right="<path d='M4 10h12m-5-5 5 5-5 5'/>", route="<path d='M3 16h5V5h9'/><circle cx=3 cy=16 r=1.500 /><circle cx=17 cy=5 r=1.500 />", wrench="<path d='M4 16l7-7a4 4 0 015-5l-3 3 1 2 2 1 3-3a4 4 0 01-5 5l-7 7z'/>",
 check="<path d='M3 10l5 5 9-11' stroke='#1fa01f' stroke-width=2.400 />", chip="<rect x=5 y=5 width=10 height=10 /><path d='M8 5V2m4 3V2M8 18v-3m4 3v-3M5 8H2m3 4H2m16-4h-3m3 4h-3'/>", scis="<circle cx=5 cy=15 r=2.200 /><circle cx=15 cy=15 r=2.200 /><path d='M6 13l8-10M14 13L6 3'/>", copy="<rect x=3 y=3 width=10 height=10 /><path d='M7 13v4h10V7h-4'/>", trig="<path d='M3 15h6V5h8'/><path d='M9 2v16' stroke='#e03030'/>")
def ic(n, s=22, c="#3b4450", dim=0): return f"<svg class=ic width={s} height={s} viewBox='0 0 20 20' fill=none stroke='{c}' stroke-width=1.6 style='opacity:{.35 if dim else 1}'>{IC[n]}</svg>"
CSS = """*{box-sizing:border-box;margin:0;padding:0}body{width:1920px;height:1080px;overflow:hidden;font:19px 'Open Sans','DejaVu Sans',Inter,sans-serif;color:#22272e;background:#fff}
.ic{vertical-align:middle;margin:0 7px}.a{position:absolute}.ttl{left:0;top:0;width:1920px;height:36px;background:#fff;line-height:36px;padding-left:46px;font-size:18px}.wb{right:14px;top:0;word-spacing:18px;color:#444}
.menu{left:0;top:36px;width:1920px;height:40px;background:#0b0b0c;color:#f4f4f4;line-height:40px;font-size:18.5px;padding-left:16px}.menu span{margin-right:26px}.menu .q{color:#aaa;border-bottom:1px solid #666;padding:0 60px 2px 6px;margin-left:8px}
.stat{right:14px;top:42px;height:28px;border:1px solid #666;border-radius:5px;color:#fff;background:#0b0b0c;line-height:26px;padding:0 10px;font-size:17px}
.nav{left:0;top:76px;width:282px;height:1004px;background:#f7f8fa;border-right:1px solid #c9ced6;font-size:18px}.nav h4{font-size:15px;letter-spacing:.5px;color:#555;padding:10px 14px 6px;font-weight:600}.nav .g{font-weight:700;padding:3px 10px;margin-top:9px;height:30px;line-height:24px}.nav .g.on{background:#dcebff;color:#1a63d8}.nav .i{font-size:17px;letter-spacing:-.2px;padding-left:38px;height:28px;line-height:28px;white-space:nowrap}.nav .i.dim{color:#a9afb8}.nav .i.s{padding-left:64px;height:26px;line-height:26px;font-size:17px}.nav .i.s{color:#22272e}.nav .i.hot{background:#cfe3ff;outline:1px solid #7fb0f5}
.tool{left:283px;top:76px;width:1637px;height:44px;border-bottom:1px solid #dfe3e8;line-height:42px;padding-left:10px}.lay{right:20px;top:82px;width:230px;height:32px;border:1px solid #b9c0c9;border-radius:4px;line-height:30px;padding:0 12px;font-size:17px;background:#fff}
.ban{left:283px;top:120px;width:1637px;height:40px;line-height:40px;padding-left:20px;font-size:20px;border-bottom:1px solid #dfe3e8;background:#fff}.ban b{font-weight:700}
.p{background:#fff;border:1px solid #c9ced6;overflow:hidden}.tabs{height:38px;background:#e9edf2;display:flex;font-size:17.5px;line-height:38px;white-space:nowrap}.tabs span{padding:0 20px;color:#444}.tabs .on{background:#fff;font-weight:700;border-bottom:3px solid #2f7de1;color:#111}.tabs i{margin-left:auto;font-style:normal;color:#667;padding-right:12px;word-spacing:8px}
.tb{height:38px;line-height:36px;padding-left:4px;border-bottom:1px solid #eceff3}.ft{position:absolute;left:0;right:0;bottom:0;height:38px;background:#fff;border-top:1px solid #dfe3e8;line-height:38px;padding-left:12px;font-size:17px;color:#777}.ft b{background:#dfe6f3;border-radius:14px;padding:3px 14px;color:#222}.ft span{margin-left:22px}
.tr{height:30px;line-height:30px;white-space:nowrap}.tr.sel{background:#dcebff}.dim{color:#8a919b}.lk{color:#1766d6;text-decoration:underline}
table{border-collapse:collapse;font-size:17.5px;width:100%}th{background:#f0f3f7;font-weight:600;text-align:left;padding:5px 12px;border:1px solid #dde2e8;white-space:nowrap}td{padding:5px 12px;border:1px solid #e8ecf0;white-space:nowrap}tr.sel td{background:#dcebff}
.code{font:20px/29px 'JetBrains Mono','DejaVu Sans Mono',monospace;font-variant-ligatures:none;white-space:pre}.ln{display:inline-block;width:56px;text-align:right;padding-right:16px;color:#98a0ab;border-right:1px solid #e3e7ec;margin-right:14px}.cur{background:#fff8d2}.k{color:#7b1fa2;font-weight:600}.c{color:#8a8f98;font-style:italic}.n{color:#0b6fb8}.s{color:#b3541e}
.card{border:1px solid #dfe3e8;background:#fff}.card h5{background:#e9edf2;font-size:17.5px;padding:7px 12px}.card .r{display:flex;height:31px;line-height:31px;padding-left:12px;font-size:17.5px}.card .r span:first-child{min-width:230px;color:#555}
.shade{left:0;top:0;width:1920px;height:1080px;background:rgba(10,18,30,.32)}.dlg{background:#fff;border:1px solid #7f8a99;box-shadow:0 14px 50px rgba(0,0,0,.45)}.dlg .dt{height:42px;line-height:42px;padding-left:46px;border-bottom:1px solid #e3e7ec;font-size:18.5px}
.btn{display:inline-block;border:1.5px solid #56606d;border-radius:20px;padding:0 26px;height:38px;line-height:35px;font-size:18.5px;margin-left:12px;background:#fff}.btn.go{background:#0f6fff;color:#fff;border-color:#0f6fff}.btn.off{color:#b5bbc4;border-color:#cfd4da}.sq{border-radius:4px;height:34px;line-height:31px;font-size:17.5px}
.in{display:inline-block;border:1px solid #aab2bd;height:34px;line-height:32px;padding:0 10px;background:#fff;font-size:18px;vertical-align:middle}.in.f{border:2px solid #2f7de1}.rd,.cb{display:inline-block;width:20px;height:20px;border:1.6px solid #56606d;vertical-align:-4px;margin-right:12px;background:#fff}.rd{border-radius:50%}.rd.on{background:radial-gradient(#111 0 40%,#fff 46%)}.cb.on{background:#0f6fff;border-color:#0f6fff}.cb.on:after{content:'';display:block;width:6px;height:11px;border:solid #fff;border-width:0 2.5px 2.500px 0;transform:translate(5px,1px) rotate(42deg)}"""
KW = r"\b(module|endmodule|input|output|inout|reg|wire|always|posedge|negedge|begin|end|if|else|assign|case|endcase|initial|localparam|parameter|integer|repeat|forever|default|for|while)\b"
TK = r"\b(set_property|get_ports|create_clock|get_cells|get_pins|get_clocks|set_input_delay|set_output_delay|set_false_path|set_max_delay|create_project|add_files|launch_runs|wait_on_run|open_run|report_timing_summary|report_utilization|open_hw_manager|connect_hw_server|open_hw_target|program_hw_devices|read_verilog|read_xdc|synth_design|opt_design|place_design|route_design|write_bitstream|write_checkpoint|puts|set|foreach|get_hw_devices|current_hw_device)\b"
def hi(l, lang="v"):
    cm = re.search(r"//.*" if lang == "v" else r"(?:^|;\s*)#.*", l)
    a, z = (l[:cm.start()], l[cm.start():]) if cm else (l, ""); out = html.escape(a, quote=False)
    out = re.sub(r'(".*?")', "\x01\\1\x02", out); out = re.sub(KW if lang == "v" else TK, "\x03\\1\x02", out); out = re.sub(r"(?<![\w#;&\x01])(\d+'[bhd]\w+|\d[\d_.]*)\b", "\x04\\1\x02", out)
    for a_, b_ in (("\x01", "<span class=s>"), ("\x03", "<span class=k>"), ("\x04", "<span class=n>"), ("\x02", "</span>")): out = out.replace(a_, b_)
    return out + (f"<span class=c>{E(z)}</span>" if z else "")
def code(lines, lang="v", cur=None, first=1, mark=None):
    lines = lines.split("\n") if isinstance(lines, str) else lines
    return "<div class=code>" + "".join(f"<div class='{'cur' if cur == i + first else ''}'{' style=background:#ffd9d6' if mark == i + first else ''}><span class=ln>{i + first}</span>{hi(l, lang) or ' '}</div>" for i, l in enumerate(lines)) + "</div>"
def tree(rows):
    "rows = [(level, open 1/closed 0/leaf None, icon colour or '', html text, selected)]"
    out = ""
    for r in rows:
        lv, op, col, t, *s = r; ar = {1: "&#9662;", 0: "&#9656;", None: ""}[op]
        dot = ic("folder", 20, "#6b7683") if col == "dir" else (f"<span style='display:inline-block;width:13px;height:13px;border-radius:50%;background:{col};margin:0 8px 0 4px'></span>" if col else "")
        out += f"<div class='tr{' sel' if s and s[0] else ''}' style='padding-left:{12 + lv * 26}px'><span style='display:inline-block;width:20px;color:#666'>{ar}</span>{dot}{t}</div>"
    return out
def tabs(names, on=0, right="? &#8211; &#9633; &#8599;"): return "<div class=tabs>" + "".join(f"<span class='{'on' if i == on else ''}'>{E(n)}{' &nbsp;&#215;' if i == on else ''}</span>" for i, n in enumerate(names)) + f"<i>{right}</i></div>"
def pane(x, y, w, h, names, body, on=0, tb="", ft=None, fon=0, pad=0):
    return f"<div class='a p' style='left:{x}px;top:{y}px;width:{w}px;height:{h}px'>{tabs(names, on)}" + (f"<div class=tb>{''.join(ic(t.strip('-'), dim=t.startswith('-')) for t in tb.split())}</div>" if tb else "") + f"<div style='padding:{pad}px'>{body}</div>" + (("<div class=ft>" + "".join(f"<b style='margin-left:{0 if not i else 16}px'>{f}</b>" if i == fon else f"<span>{f}</span>" for i, f in enumerate(ft)) + "</div>") if ft else "") + "</div>"
NAV = [("Project Manager", ["Settings", "Add Sources", "Language Templates", "IP Catalog"]), ("IP Integrator", ["Create Block Design", "-Open Block Design", "-Generate Block Design"]), ("Simulation", ["Run Simulation"]), ("RTL Analysis", [">Run Linter", "+Open Elaborated Design"]), ("Synthesis", [">Run Synthesis", "+Open Synthesized Design"]), ("Implementation", [">Run Implementation", "+Open Implemented Design"]), ("Program and Debug", ["^Generate Bitstream", "+Open Hardware Manager"])]
def nav(on="Project Manager", hot=None, sub=None, ren=None, short=()):
    out = "<div class='a nav'><h4>FLOW NAVIGATOR</h4>"
    for g, items in NAV:
        cl = g in short; out += f"<div class='g{' on' if g == on else ''}'><span style='font-size:13px;color:#777'>{'&#9656;' if cl else '&#9662;'}</span>&nbsp; {g}</div>"
        if cl: continue
        for i in items:
            m, t = (i[0], i[1:]) if i[0] in "->+^" else ("", i); t2 = (ren or {}).get(t, t); pre = {">": ic("play", 17), "^": ic("bit", 18), "+": f"<span style='color:#777;margin:0 9px 0 7px;font-size:15px'>{'&#9662;' if sub and t in sub else '&#9656;'}</span>"}.get(m, "")
            out += f"<div class='i{' dim' if m == '-' and t2 == t else ''}{' hot' if hot == t else ''}' style='padding-left:{30 if pre else 46}px'>{pre}{'<b>' + t2 + '</b>' if t2 != t else t2}</div>"
            for s in (sub or {}).get(t, []): out += f"<div class='i s{' hot' if hot == s else ''}'>{s}</div>"
    return out + "</div>"
def page(body): return f"<!doctype html><meta charset=utf-8><style>{CSS}</style><body>{body}</body>"
LOGO = "<svg class=a style='left:12px;top:8px' width=22 height=22 viewBox='0 0 22 22'><rect width=22 height=22 rx=4 fill='#1b6ef3'/><path d='M5 6l6 11 6-11' stroke='#fff' stroke-width=3 fill=none /></svg>"
def main(ban, body, proj="blink", on="Project Manager", stat="", layout="Default Layout", over="", path="C:/fpga", **nv):
    return page(f"<div class='a ttl'>{LOGO}{proj} - [{path}/{proj}/{proj}.xpr] - Vivado 2026.2<span class='a wb'>&#8211; &#9633; &#10005;</span></div><div class='a menu'>" + "".join(f"<span>{m}</span>" for m in "File Edit Flow Tools Reports Window Layout View Help".split()) + f"<span class=q>&#128269; Quick Access</span></div>" + (f"<div class='a stat'>{stat}</div>" if stat else "")
        + nav(on, **nv) + f"<div class='a tool'>{''.join(ic(t.strip('-'), dim=t[0] == '-') for t in '-save -undo -redo copy -x play bit gear sigma'.split())}</div><div class='a lay'>&#9638; {layout}<span style='float:right'>&#9662;</span></div><div class='a ban'>{ban}<span class='a' style='right:16px;color:#667'>? &#215;</span></div>" + body + over)
def dlg(title, w, h, body, btns=(), x=None, y=None, shade=1, help_=1):
    x = (1920 - w) // 2 if x is None else x; y = (1080 - h) // 2 if y is None else y
    b = "".join(f"<span class='btn {'go' if t[0] == '*' else 'off' if t[0] == '-' else ''}'>{t.strip('*-')}</span>" for t in btns)
    return ("<div class='a shade'></div>" if shade else "") + f"<div class='a dlg' style='left:{x}px;top:{y}px;width:{w}px;height:{h}px'><div class='a' style='left:0;top:2px'>{LOGO}</div><div class=dt>{title}<span class=a style='right:18px'>&#10005;</span></div>{body}" + (f"<div class=a style='left:0;right:0;bottom:0;height:72px;border-top:1px solid #dfe3e8;line-height:68px;text-align:right;padding-right:26px'><span class=a style='left:26px;top:20px;width:30px;height:30px;line-height:27px;border:1.6px solid #56606d;border-radius:50%;text-align:center'>?</span>{b}</div>" if btns else "") + "</div>"
def wizard(step, n, head, sub, body, btns=("Cancel", "Back", "*Next"), title="New Project", w=1240, h=880):
    dots = "".join(f"<span class=a style='left:{30 + i * 112}px;top:62px;width:40px;height:40px;line-height:36px;border-radius:50%;text-align:center;border:1.8px solid {'#2f7de1' if i + 1 == step else '#c3c9d1'};background:{'#dcebff' if i + 1 == step else '#fff'};color:{'#1a63d8' if i + 1 == step else '#777'}'>{i + 1}</span>" + (f"<span class=a style='left:{72 + i * 112}px;top:82px;width:68px;height:1.5px;background:#c3c9d1'></span>" if i < n - 1 else "") for i in range(n)) if step else ""
    t = 122 if step else 60
    return dlg(title, w, h, dots + f"<div class=a style='left:32px;top:{t}px'><b style='font-size:22px'>{head}</b><div style='margin-top:8px;color:#444'>{sub}</div></div><div class=a style='left:32px;top:{t + 96}px;width:{w - 64}px'>{body}</div>", btns)
def table(hd, rows, sel=None, style=""): return f"<table style='{style}'><tr>" + "".join(f"<th>{h}</th>" for h in hd) + "</tr>" + "".join(f"<tr class='{'sel' if i == sel else ''}'>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for i, r in enumerate(rows)) + "</table>"
OK_ = ic("check", 20)
def sources(top="blink (blink.v)", xdc=("arty.xdc",), sim="tb (tb.v) (1)", sel=0, subs=(), x=283, y=161, w=560, h=430):
    B, C_ = "#1a7fb5", "#c98a00"
    rows = [(0, 1, "dir", f"Design Sources <span class=dim>({1 if top else 0})</span>")] + ([(1, 1 if subs else None, B, f"<b>{top}</b>", sel == 1)] if top else []) + [(2, None, B, s) for s in subs] + [(0, 1, "dir", f"Constraints <span class=dim>({len(xdc)})</span>"), (1, 1 if xdc else None, "dir", "constrs_1")] + [(2, None, C_, f, sel == 2) for f in xdc] + [(0, 1, "dir", f"Simulation Sources <span class=dim>({1 if top or sim else 0})</span>"), (1, 1 if sim else None, "dir", "sim_1")] + ([(2, 0, B, f"<b>{sim}</b>", sel == 3)] if sim else [])
    return pane(x, y, w, h, ["Sources"], tree(rows), tb="search col exp plus", ft=["Hierarchy", "Libraries", "Compile Order"])
def props(t="Select an object to see properties", x=283, y=591, w=560, h=190, name="Properties"): return pane(x, y, w, h, [name], f"<div style='padding:34px 20px;color:#8a919b;text-align:center'>{t}</div>" if not t.startswith("<") else t)
RES = ["Tcl Console", "Messages", "Log", "Reports", "Design Runs"]
def results(body, on=4, names=None, tb="search col exp", x=283, y=781, w=1637, h=299, pad=0): return pane(x, y, w, h, names or RES, body, on, tb, pad=pad)
def runs(s="Not started", i="Not started", sv=(), iv=()):
    hd = ["Name", "Constraints", "Status", "WNS", "TNS", "WHS", "THS", "Total Power", "LUT", "FF", "BRAM", "DSP", "Elapsed", "Run Strategy"]
    row = lambda n, st, v, d, ind: [f"<span style='padding-left:{ind}px'>{OK_ if 'Complete' in st else '&#9655;&nbsp;'}{n}</span>", "constrs_1", st, *(list(v) + [""] * (10 - len(v))), d]
    return table(hd, [row("synth_1", s, sv, "Vivado Synthesis Defaults", 0), row("impl_1", i, iv, "Vivado Implementation Defaults", 26)])
def editor(name, lines, lang="v", x=843, y=161, w=1077, h=620, cur=None, mark=None, tabs_=("Project Summary",), first=1): return pane(x, y, w, h, [*tabs_, name], code(lines, lang, cur, first, mark), on=len(tabs_), tb="search -save undo redo scis copy")
def cards(items):
    "items = [(x, y, w, h, title, [(key, value)...])]"
    return "".join(f"<div class='a card' style='left:{x}px;top:{y}px;width:{w}px;height:{h}px'><h5>{t}</h5>" + "".join(f"<div class=r><span>{k}</span><span>{v}</span></div>" for k, v in r) + "</div>" for x, y, w, h, t, r in items)
