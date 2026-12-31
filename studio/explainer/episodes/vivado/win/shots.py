"python3 shots.py w1 [names]: draws the windows of w1.py to public/vivado/<name>.jpg"
import sys, importlib, pathlib, subprocess, json, tempfile, os
H = pathlib.Path(__file__).parent; sys.path.insert(0, str(H)); out = H.parents[2] / "public" / "vivado"; out.mkdir(exist_ok=True)
m = importlib.import_module(sys.argv[1]); W = {k: v for k, v in m.W.items() if len(sys.argv) < 3 or k in sys.argv[2:]}
import re
for o in H.glob("w*.py"):  # a name may belong to one file only, otherwise an older part shows a wrong window
    if o.stem != sys.argv[1]:
        both = set(re.findall(r'W\["(\w+)"\]', o.read_text())) & set(m.W);
        if both and o.stem not in ("win",): sys.exit(f"names used twice in {o.stem}: {both}")
d = tempfile.mkdtemp(); jobs = []
for k, v in W.items(): p = f"{d}/{k}.html"; open(p, "w").write(v); jobs.append([p, str(out / f"{k}.jpg"), k])
js = "const {chromium}=require('playwright');(async()=>{const J=%s;const P={};const b=await chromium.launch();const c=await b.newContext({viewport:{width:1920,height:1080},deviceScaleFactor:1.6});await Promise.all([0,1,2].map(async i=>{const p=await c.newPage();for(let k=i;k<J.length;k+=3){await p.goto('file://'+J[k][0]);await p.evaluate(()=>document.fonts.ready);P[J[k][2]]=await p.evaluate(()=>{const o=[];const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){const s=n.textContent.replace(/\\u00a0/g,' ').trim();if(!s)continue;const r=document.createRange();r.selectNodeContents(n);const b=r.getBoundingClientRect();if(b.width)o.push([s,Math.round(b.x),Math.round(b.y),Math.round(b.width),Math.round(b.height)]);}document.querySelectorAll('.code>div').forEach(d=>{const l=d.querySelector('.ln');if(!l)return;const r=document.createRange();r.selectNodeContents(d);const b=r.getBoundingClientRect(),c=l.getBoundingClientRect();o.push(['@'+l.textContent,Math.round(c.right+4),Math.round(c.top),Math.round(Math.max(60,b.right-c.right)),Math.round(c.height)]);});return o;});await p.screenshot({path:J[k][1],type:'jpeg',quality:88});}}));require('fs').writeFileSync(process.env.POS,JSON.stringify(P));await b.close();})()" % json.dumps(jobs)
pf = H / "pos.json"; tmp = d + "/pos"; subprocess.run(["node", "-e", js], check=True, env={**os.environ, "POS": tmp}); q = json.loads(pf.read_text()) if pf.exists() else {}; q.update(json.load(open(tmp))); pf.write_text(json.dumps(q, ensure_ascii=False)); print(len(jobs), "windows"); print(" ".join(j[1] for j in jobs))
