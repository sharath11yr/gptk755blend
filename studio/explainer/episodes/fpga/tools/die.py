"""Makes src/course/fpgdie.json: the real tile map of the Artix-7 die (XC7A35T uses the XC7A50T layout) from the open database f4pga/prjxray-db (CC0).
usage: python3 die.py <folder prjxray-db/artix7>.  Runs: [class, column, first row from below, height]"""
import json, sys, collections, csv, pathlib
A = pathlib.Path(sys.argv[1]); g = json.load(open(A / "xc7a50t/tilegrid.json")); H = 157; m = {}
K = lambda t: ("L" if t.startswith("CLBLL") else "M" if t.startswith("CLBLM") else "i" if t in ("INT_L", "INT_R") else "B" if t in ("BRAM_L", "BRAM_R") else "D" if t in ("DSP_L", "DSP_R") else "O" if t.startswith(("LIOB33", "RIOB33")) else "o" if t.startswith(("LIOI3", "RIOI3")) else
  "C" if t.startswith(("CMT_TOP", "CMT_FIFO")) else "G" if t.startswith("GTP_C") else "P" if t.startswith("PCIE") else "U" if t.startswith(("CLK_BUFG_TOP", "CLK_BUFG_BOT")) else "F" if t.startswith(("CFG_CENTER", "MONITOR")) else "H" if t.startswith("HCLK") or t.startswith("CLK_HROW") else None)
for t in g.values():
    k = K(t["type"]); y = H - 1 - t["grid_y"]
    if k is None: continue
    for d in range(5 if k in "BD" else 1): m[(t["grid_x"], y + d)] = k   # a memory or multiplier tile is 5 rows high
runs = []
for x in range(115):
    y = 0
    while y < H:
        k = m.get((x, y))
        if not k: y += 1; continue
        n = 5 if k in "BD" else 1
        if k in "CGPUF":
            while m.get((x, y + n)) == k: n += 1
        runs.append([k, x, y, n]); y += n
pins = {}
for r in csv.DictReader(open(A / "xc7a35tcsg324-1/package_pins.csv")): t = g[r["tile"]]; pins[r["pin"]] = [t["grid_x"], H - 1 - t["grid_y"]]
out = {"w": 115, "h": H, "pins": {p: pins[p] for p in "E3 H5 J5 T9 T10 D9 C9 B9 B8 A8 C11 C10 A10 D10 A9 G6 F6 E1 C2 G3 J4 G4 J3 J2 H4 K1 H6 K2".split()}, "k": "".join(r[0] for r in runs), "v": [q for r in runs for q in r[1:]]}
p = pathlib.Path(__file__).resolve().parents[3] / "src/course/fpgdie.json"; p.write_text(json.dumps(out, separators=(",", ":"))); print(collections.Counter(out["k"]), p.stat().st_size, out["pins"])
