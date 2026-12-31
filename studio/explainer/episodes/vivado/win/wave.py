"waves from a real simulation (VCD) drawn as in the wave window"
import re
def vcd(f):
    names, val, sc = {}, {}, []; t = 0
    for l in open(f):
        l = l.strip()
        if l.startswith("$scope"): sc.append(l.split()[2])
        elif l.startswith("$upscope"): sc.pop()
        elif l.startswith("$var"): p = l.split(); names.setdefault(p[3], []).append(".".join(sc + [p[4]])); val.setdefault(p[3], [])
        elif l.startswith("#"): t = int(l[1:]) / 1000
        elif l[:1] in "01xz" and l[1:] in val: val[l[1:]].append((t, l[0]))
        elif l[:1] == "b" and " " in l: v, k = l[1:].split(); val.get(k, []).append((t, v))
    return {n: val[k] for k, L in names.items() for n in L}
def wave(rows, t0, t1, w=900, rh=44, cur=None, unit="ns", marks=(), sel=None, nw=230, vw=110, end=None, tick=None):
    "rows = [(name, changes, radix 'u'|'b'|'h'|'a'nalog|None, value text)] -> html"
    W = w - nw - vw; X = lambda t: (max(t0, min(t1, t)) - t0) / (t1 - t0) * W; H = 40 + sum(r[4] if len(r) > 4 else rh for r in rows) + 30; s = f"<rect width={W} height=1200 fill='#000'/>"
    st = tick or next(x for x in (1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000, 5000, 10000, 20000, 50000, 100000) if (t1 - t0) / x <= 8); k = t0 - t0 % st + (st if t0 % st else 0)
    while k <= t1: s += f"<path d='M{X(k):.1f} 28V1200' stroke='#555' stroke-width=1 /><text x={X(k) + 4:.1f} y=22 fill='#fff' font-size=16>{k:g} {unit}</text>"; k += st
    y = 40; nm = vl = ""
    for r in rows:
        n, ch, rx, vt = r[:4]; h = r[4] if len(r) > 4 else rh; a, b = y + 7, y + h - 9; bg = "background:#2b62c4;" if n == sel else ""
        nm += f"<div style='height:{h}px;line-height:{h}px;padding-left:12px;{bg}white-space:nowrap'>{n}</div>"; vl += f"<div style='height:{h}px;line-height:{h}px;padding-left:12px;{bg}'>{vt}</div>"
        c = [(t, v) for t, v in ch if t <= t1]; pr = [x for x in c if x[0] <= t0]; c = ([(t0, pr[-1][1])] if pr else []) + [x for x in c if x[0] > t0]; e = min(t1, end if end is not None else t1)
        if rx is None:
            d = ""; 
            if len(c) > W / 3: s += f"<rect x=0 y={a} width={X(e):.1f} height={b - a} fill='#00e000'/>"
            else:
                for i, (t, v) in enumerate(c):
                    if t > e: break
                    x, yy = X(t), a if v == "1" else b if v == "0" else (a + b) / 2; z = X(min(e, c[i + 1][0] if i + 1 < len(c) else e)); d += f"{'M' if not d else 'L'}{x:.1f} {yy}H{z:.1f}"
                    if v == "1": s += f"<rect x={x:.1f} y={a} width={z - x:.1f} height={b - a} fill='#0a5a0a'/>"
                    if v in "xz": s += f"<path d='M{x:.1f} {(a + b) / 2}H{z:.1f}' stroke='{'#ff3030' if v == 'x' else '#4080ff'}' stroke-width=5 />"
                s += f"<path d='{d}' stroke='#00e000' stroke-width=2 fill=none />"
        elif rx == "a":
            mx = max(int(v, 2) for _, v in c) or 1; d = " ".join(f"{'M' if not i else 'L'}{X(t):.1f} {b - (b - a) * int(v, 2) / mx:.1f}" for i, (t, v) in enumerate(c)); s += f"<path d='{d}' stroke='#00e000' stroke-width=2 fill=none />"
        else:
            m = (a + b) / 2
            for i, (t, v) in enumerate(c):
                if t > e: break
                x, z = X(t), X(min(e, c[i + 1][0] if i + 1 < len(c) else e)); tx = v if rx == "b" else "X" if "x" in v else (f"{int(v, 2):x}" if rx == "h" else str(int(v, 2))) if rx in "uh" else v; co = "#ff3030" if "x" in v else "#00e000"
                if z - x > 6: s += f"<path d='M{x:.1f} {m}L{x + 4:.1f} {a}H{z - 4:.1f}L{z:.1f} {m}L{z - 4:.1f} {b}H{x + 4:.1f}Z' stroke='{co}' stroke-width=1.6 fill=none />" + (f"<text x={(x + z) / 2:.1f} y={m + 6} fill='#fff' font-size=17 text-anchor=middle>{tx}</text>" if z - x > 11 * len(tx) + 8 else "")
                else: s += f"<rect x={x:.1f} y={a} width={max(1, z - x):.1f} height={b - a} fill='#00a000'/>"
        y += h
    for m, co in marks: s += f"<path d='M{X(m):.1f} 28V1200' stroke='{co}' stroke-width=2.500 /><rect x={X(m) - 4:.1f} y=0 width=110 height=26 fill='{co}'/><text x={X(m) + 4:.1f} y=19 fill='#000' font-size=17 font-weight=700>{m:.3f} {unit}</text>"
    if cur is not None: s += f"<path d='M{X(cur):.1f} 28V1200' stroke='#ffe600' stroke-width=2.500 /><rect x={min(W - 122, X(cur) - 4):.1f} y=0 width=122 height=26 fill='#ffe600'/><text x={min(W - 118, X(cur)):.1f} y=19 fill='#000' font-size=17 font-weight=700>{cur:.3f} {unit}</text>"
    hd = lambda t: f"<div style='height:40px;line-height:40px;padding-left:12px;background:#e9edf2;color:#111;font-weight:700'>{t}</div>"
    return f"<div style='display:flex;background:#000;color:#fff;height:1200px;font-size:18px'><div style='width:{nw}px;border-right:2px solid #888;overflow:hidden'>{hd('Name')}{nm}</div><div style='width:{vw}px;border-right:2px solid #888;overflow:hidden'>{hd('Value')}{vl}</div><svg width={W} height=1200 font-family='DejaVu Sans'>{s}</svg></div>"
