"""Проверка разбираемости шаблонов каталога (см. DECISIONS.md, раздел 4).
Запуск: python3 tools/check_disassembly.py [папка для временных страниц]
Берёт TEMPLATES / BLOCKS из gen_catalog.py, применяет операции к данным шаблона (список блоков + тексты),
собирает изменённые страницы во временную папку (не в репозиторий), сравнивает содержимое до и после
и проверяет телефонную ширину 390 px в headless Chrome. Результат — JSON в stdout и в <папка>/result.json.
"""
import json, os, random, re, runpy, subprocess, sys, html
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/dischk"
os.makedirs(OUT, exist_ok=True)
G = runpy.run_path(os.path.join(ROOT, "tools", "gen_catalog.py"))   # пересобирает страницы каталога тем же содержимым
TEMPLATES, BLOCKS, FAMS, tpl_block, HEAD = G["TEMPLATES"], G["BLOCKS"], G["FAMS"], G["tpl_block"], G["HEAD"]
BGS = ["color", "photo", "photo-dark", "gradient", "transparent"]
css = open(os.path.join(ROOT, "css", "blocks.css")).read()

class P(HTMLParser):
    def __init__(s): super().__init__(); s.texts = []; s.skel = []; s.ids = []; s.hrefs = []
    def handle_starttag(s, tag, attrs):
        a = dict(attrs); s.skel.append(tag + "." + (a.get("class") or ""))
        if a.get("id"): s.ids.append(a["id"])
        if tag == "a" and a.get("href"): s.hrefs.append(a["href"])
        if "for" in a: s.hrefs.append("for:" + a["for"])
    def handle_data(s, d):
        d = " ".join(d.split())
        if d: s.texts.append(d)
def parse(h): p = P(); p.feed(h); return p
def texts(h): return parse(h).texts

comps = {}
for fid, _, _, vs in FAMS:
    comps[fid] = [v.split('data-composition="')[1].split('"')[0] for v in vs]

res = {"templates": {}, "static_cases": [], "family_schema": {}}

# ---------- схема полей по видам семейства (из JSON-примеров каталога) ----------
idx = open(os.path.join(ROOT, "index.html")).read()
fam_keys = {}
for m in re.finditer(r'<article class="variant" id="[^"]*" data-family="([^"]+)" data-composition="([^"]+)">(.*?)</article>', idx, re.S):
    fam, comp, body = m.groups()
    fields = re.findall(r"<li><code>([^<]+)</code>", body)
    pre = re.search(r"<pre>(.*?)</pre>", body, re.S)
    try: dk = sorted(json.loads(html.unescape(pre.group(1)))["data"].keys())
    except Exception: dk = None
    fam_keys.setdefault(fam, {})[comp] = (sorted(set(f.split(" ")[0].replace("[]", "").split(".")[0] for f in fields)), dk)
for fam, d in fam_keys.items():
    fsets = {c: tuple(v[0]) for c, v in d.items()}; ksets = {c: tuple(v[1] or ()) for c, v in d.items()}
    res["family_schema"][fam] = {"fields_equal": len(set(fsets.values())) == 1, "datakeys_equal": len(set(ksets.values())) == 1,
        "fields": {c: list(v) for c, v in fsets.items()} if len(set(fsets.values())) > 1 else None,
        "datakeys": {c: list(v) for c, v in ksets.items()} if len(set(ksets.values())) > 1 else None}

def page_of(t, blocks):
    return "".join(tpl_block(t, f, c, bg) for f, c, bg in blocks)

static = []   # {id, tpl, op, html, w}
for t in TEMPLATES:
    tid, bl = t["id"], t["blocks"]; r = {}
    base = [tpl_block(t, f, c, bg) for f, c, bg in bl]
    # 1. состав из каталога + структура без собственной вёрстки
    missing = [(f, c) for f, c, _ in bl if (f, c) not in BLOCKS]
    skel_diff = []
    for (f, c, bg), b in zip(bl, base):
        if parse(b).skel != parse(BLOCKS[(f, c)]).skel: skel_diff.append(f"{f}/{c}")
    allhtml = "".join(base)
    dead = [o for o, n in t["repl"] if not any(o in BLOCKS[(f, c)] for f, c, _ in bl)]
    r["catalog_only"] = {"ok": not missing and not skel_diff, "missing": missing, "skeleton_differs": skel_diff, "inline_style_or_script": bool(re.search(r"<script|<style", allhtml)), "dead_replacements": len(dead)}
    # 2. удаление секций
    del_bad = []
    for i in range(len(bl)):
        rest = base[:i] + base[i + 1:]
        if [texts(x) for x in rest] != [texts(x) for j, x in enumerate(base) if j != i]: del_bad.append(i)
        ids = [x for b in rest for x in parse(b).ids]
        if len(ids) != len(set(ids)): del_bad.append(("dup-ids", i))
    ids0 = [x for b in base for x in parse(b).ids]
    allids = set(ids0); targets = [h for b in base for h in parse(b).hrefs if h.startswith("#") and len(h) > 1]
    dangling = [h for h in targets if h[1:] not in allids]
    r["delete"] = {"ok": not del_bad, "bad": del_bad, "cross_block_anchors": [h for h in targets], "dup_ids_original": len(ids0) - len(allids)}
    for i in range(len(bl)):
        static.append(dict(id=f"{tid}|delete-{i}", tpl=tid, op="delete", html="".join(base[:i] + base[i + 1:]), w=390))
    # 3. фон
    bg_bad = []
    for i, (f, c, bg) in enumerate(bl):
        for nb in BGS:
            nbk = tpl_block(t, f, c, nb)
            a, b2 = re.sub(r'data-bg="[^"]*"', "", base[i], count=1), re.sub(r'data-bg="[^"]*"', "", nbk, count=1)
            if a != b2 or texts(base[i]) != texts(nbk): bg_bad.append((i, nb))
    css_ok = {b: (f'data-bg="{b}"' in css or b == "color") for b in BGS}
    r["bg"] = {"ok": not bg_bad, "bad": bg_bad, "css_rules": css_ok}
    for nb in BGS:
        static.append(dict(id=f"{tid}|bg-{nb}", tpl=tid, op="bg", html=page_of(t, [(f, c, nb) for f, c, _ in bl]), w=390))
    # 4. порядок
    rnd = random.Random(7); order = list(range(len(bl))); rnd.shuffle(order)
    perms = {"reverse": list(range(len(bl)))[::-1], "shuffle": order, "header-last": list(range(1, len(bl))) + [0]}
    ord_bad = []
    for name, p in perms.items():
        pb = [base[i] for i in p]
        if sorted(sum((texts(x) for x in pb), [])) != sorted(sum((texts(x) for x in base), [])): ord_bad.append(name)
        static.append(dict(id=f"{tid}|order-{name}", tpl=tid, op="order", html="".join(pb), w=390))
    same_adj = sum(1 for a, b in zip(bl, bl[1:]) if a[2] == b[2])
    r["order"] = {"ok": not ord_bad, "bad": ord_bad, "adjacent_same_bg_original": same_adj, "adjacent_same_bg_reverse": sum(1 for a, b in zip(bl[::-1], bl[::-1][1:]) if a[2] == b[2])}
    # 5. смена вида
    sw = []
    for i, (f, c, bg) in enumerate(bl):
        for c2 in comps[f]:
            if c2 == c: continue
            nb = tpl_block(t, f, c2, bg)
            o, n = texts(base[i]), texts(nb)
            lost = [x for x in o if x not in n]
            sw.append(dict(block=f"{f}/{c}", to=c2, old_units=len(o), absent_in_new=len(lost), demo_residue=bool(re.search("Опор", " ".join(n)))))
            static.append(dict(id=f"{tid}|swap-{i}-{c2}", tpl=tid, op="swap", html="".join(base[:i] + [nb] + base[i + 1:]), w=390))
    r["swap"] = sw
    # 6. сквозные
    hf = [(f, c) for f, c, _ in bl if f in ("header", "footer")]
    r["through"] = {"header_first": bl[0][0] == "header", "footer_last": bl[-1][0] == "footer", "header_footer_in_page_list": hf,
                    "nav": re.findall(r'<nav class="nav">(.*?)</nav>', base[0], re.S)[:1]}
    static.append(dict(id=f"{tid}|original", tpl=tid, op="original", html="".join(base), w=390))
    res["templates"][tid] = r

# блоки для проверки повторяемых групп: все (семейство, вид), как они стоят в шаблонах (с текстами шаблона)
rep = []
seen = set()
for t in TEMPLATES:
    for f, c, bg in t["blocks"]:
        if (f, c) in seen: continue
        seen.add((f, c)); rep.append(dict(id=f"{t['id']}|{f}/{c}", fam=f, comp=c, html=tpl_block(t, f, c, bg)))
# и остальные виды каталога, которых нет в шаблонах (для полноты)
for (f, c), b in BLOCKS.items():
    if (f, c) not in seen: seen.add((f, c)); rep.append(dict(id=f"catalog|{f}/{c}", fam=f, comp=c, html=b))
res["repeat_blocks"] = len(rep)
# контрольный случай: детектор переполнения должен его поймать
static.append(dict(id="canary|overflow", tpl="canary", op="canary", html='<div style="width:600px;height:20px;background:red">x</div>', w=390))

RUNNER = r"""
<script>
const STATIC = %s, REP = %s;
const norm = s => s.replace(/\s+/g, " ").trim();
function mk(html, w){ const f=document.createElement("div"); f.className="frame"; f.style.width=w+"px"; f.innerHTML=html; document.getElementById("stage").appendChild(f); return f; }
function clipped(el, root){ for(let p=el.parentElement; p && p!==root; p=p.parentElement){ const o=getComputedStyle(p).overflowX; if(o!=="visible") return true; } return false; }
function measure(f, w){
  const off=[]; const fr=f.getBoundingClientRect();
  f.querySelectorAll("*").forEach(e=>{ const r=e.getBoundingClientRect(); if(!r.width||!r.height) return;
    if((r.right-fr.left>w+1||r.left-fr.left<-1) && !clipped(e,f)) off.push(e.tagName.toLowerCase()+"."+(e.className.baseVal!==undefined?e.className.baseVal:e.className)); });
  return {sw: f.scrollWidth, over: f.scrollWidth>w+1, offenders: off.slice(0,4), n: off.length};
}
const sig=c=>c.tagName+"."+String(c.className.baseVal!==undefined?c.className.baseVal:c.className).replace(/btn--\S+/g,"").trim();
function groups(f){ const gs=[]; f.querySelectorAll("*").forEach(e=>{ if(e.closest("svg")) return; const k={}; [...e.children].forEach(c=>{ const s=sig(c); (k[s]=k[s]||[]).push(c); });
  Object.values(k).forEach(a=>{ if(a.length>=2 && getComputedStyle(a[0]).display!=="none") gs.push(a); }); }); return gs; }
function overlap(items){ const rs=items.map(i=>i.getBoundingClientRect()).filter(r=>r.width>0&&r.height>0); for(let i=0;i<rs.length;i++)for(let j=i+1;j<rs.length;j++){ const a=rs[i],b=rs[j]; const ox=Math.min(a.right,b.right)-Math.max(a.left,b.left), oy=Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top); if(ox>2&&oy>2) return true; } return false; }
const out={static:[], rep:[]};
for(const c of STATIC){ const f=mk(c.html,c.w); const m=measure(f,c.w); out.static.push({id:c.id,op:c.op,tpl:c.tpl,...m}); f.remove(); }
for(const b of REP){
  for(const w of [390,700,1100]){
    const f0=mk(b.html,w); const gs0=groups(f0); const n=gs0.length; const t0=norm(f0.textContent); const base=measure(f0,w); f0.remove();
    for(let g=0; g<n; g++){
      const res={id:b.id,fam:b.fam,comp:b.comp,w,g,base_over:base.over};
      for(const op of ["add1","add_to_8","del1","del_to_1"]){
        const f=mk(b.html,w); const grp=groups(f)[g]; const tx=grp[0].tagName.toLowerCase()+"."+grp[0].className; const cnt=grp.length; res.group=tx; res.count=cnt; const par=grp[0].parentElement; let ok=true, t1;
        if(op.startsWith("add")){ const target=op==="add1"?cnt+1:Math.max(8,cnt+1); for(let k=cnt;k<target;k++){ const cl=grp[grp.length-1].cloneNode(true); grp[grp.length-1].after(cl); } }
        else { const target=op==="del1"?cnt-1:1; for(let k=cnt;k>target;k--){ const last=[...par.children].filter(x=>sig(x)===sig(grp[0])).pop(); last.remove(); } }
        t1=norm(f.textContent);
        const items=[...par.children].filter(x=>sig(x)===sig(grp[0]));
        const m=measure(f,w); res[op]={over:m.over, offenders:m.offenders, overlap:overlap(items), n_items:items.length, text_kept: op.startsWith("add")? t1.length>=t0.length : t1.length<=t0.length};
        f.remove();
      }
      out.rep.push(res);
    }
  }
}
document.getElementById("res").textContent=JSON.stringify(out);
</script>"""
head = HEAD("dischk").replace("<head>", f'<head><base href="file://{ROOT}/">', 1)
page = head + '<div id="stage" style="width:1200px"></div><pre id="res"></pre>' + RUNNER % (json.dumps(static, ensure_ascii=False), json.dumps(rep, ensure_ascii=False)) + "</body></html>"
pp = os.path.join(OUT, "runner.html"); open(pp, "w").write(page)
dom = subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--allow-file-access-from-files", "--window-size=1300,900", "--virtual-time-budget=60000", "--dump-dom", "file://" + pp], capture_output=True, text=True, timeout=600).stdout
m = re.search(r'<pre id="res">(.*?)</pre>', dom, re.S)
browser = json.loads(html.unescape(m.group(1)))
res["browser"] = browser
json.dump(res, open(os.path.join(OUT, "result.json"), "w"), ensure_ascii=False, indent=1)
print("ok", len(static), "static cases,", len(browser["rep"]), "repeat-group cases ->", os.path.join(OUT, "result.json"))
