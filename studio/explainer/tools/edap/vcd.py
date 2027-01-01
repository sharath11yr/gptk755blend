"vcd.py <dump.vcd> <tb.sig,tb.dut.sig,...> -> JSON in the form that the viewer page reads"
import sys, json, re
def read(path, want):
    scope, ids, vars_, t, unit, end = [], {}, {}, 0, [1, "s"], 0
    body = open(path).read(); m = re.search(r"\$timescale\s+(\d+)\s*(\w+)\s+\$end", body); unit = [int(m[1]), m[2]] if m else unit
    for ln in body.split("\n"):
        w = ln.split()
        if not w: continue
        if w[0] == "$scope": scope.append(w[2])
        elif w[0] == "$upscope": scope.pop()
        elif w[0] == "$var": ids.setdefault(w[3], []).append((w[1], int(w[2]), w[4] + (w[5].replace(" ", "") if len(w) > 6 else ""), ".".join(scope)))
        elif w[0][0] == "#": t = int(w[0][1:]); end = max(end, t)
        elif w[0][0] in "bB" and len(w) == 2: vars_.setdefault(w[1], {})[t] = w[0][1:]
        elif w[0][0] in "01xzXZ" and w[0][1:] in ids: vars_.setdefault(w[0][1:], {})[t] = w[0][0]
    out, idx = {}, []
    for n in want:
        k = next((i for i, L in ids.items() for q in L if (q[3] + "." + q[2].split("[")[0]) == n), None); assert k, f"no signal {n}"
        q = next(q for q in ids[k] if (q[3] + "." + q[2].split("[")[0]) == n); W = q[1]; d = {}
        for tt, v in vars_[k].items():
            v = v.upper(); d[tt] = (int(v) if v in "01" else v) if W == 1 else v.lower() 
        key = str(len(idx) + 1); sig = dict(name=q[2], type=q[0], scope=q[3]); out[key] = dict(signals=[sig], width=W, data=d); idx.append(dict(id=key, signal=sig))
    return dict(timescale=dict(number=unit[0], unit=unit[1]), start=0, end=end, vars=out), idx
if __name__ == "__main__": d, i = read(sys.argv[1], sys.argv[2].split(",")); print(json.dumps([d, i]))
