import json, re, glob, importlib.util, sys, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
PARTS = [
    dict(id="nombres", subject="maths", title="Nombres et calculs", color="var(--blue)"),
    dict(id="fonctions", subject="maths", title="Fonctions", color="var(--red)"),
    dict(id="geometrie", subject="maths", title="Géométrie", color="var(--teal)"),
    dict(id="stats", subject="maths", title="Statistiques et probabilités", color="var(--amber)"),
    dict(id="transversal", subject="maths", title="Parties transversales", color="var(--slate)"),
    dict(id="matiere", subject="pc", title="Constitution et transformations de la matière", color="var(--teal)"),
    dict(id="mouvement", subject="pc", title="Mouvement et interactions", color="var(--red)"),
    dict(id="ondes", subject="pc", title="Ondes et signaux", color="var(--blue)"),
    dict(id="mesures", subject="pc", title="Mesures et incertitudes", color="var(--slate)"),
]
chapters = []
sys.path.insert(0, os.path.abspath("content"))
for f in sorted(glob.glob("content/[a-z]*.py")):
    spec = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    chapters.append(m.CH)
order = [p["id"] for p in PARTS]
chapters.sort(key=lambda c: order.index(c["part"]))

MATH = re.compile(r"\$\$.+?\$\$|\$[^$]+?\$", re.S)
def fixc(s):
    return MATH.sub(lambda m: re.sub(r"(\d),(\d)", r"\1{,}\2", m.group(0)).replace("<", "\\lt "), s)
REL = {"iff","approx","le","ge","leq","geq","neq","Rightarrow","Leftarrow","lt","gt","cup"}
def vlen(s):
    s = re.sub(r"\\(dfrac|frac)\{([^{}]*)\}\{([^{}]*)\}", lambda m: max(m.group(2), m.group(3), key=len), s)
    s = re.sub(r"\\[a-zA-Z]+", "x", s)
    return len(re.sub(r"[{}\s^_]", "", s))
def split_math(t):
    if vlen(t) <= 22: return [t]
    cuts, depth, lr, i = [], 0, 0, 0
    listy = t.count("\\,;") >= 4 and "[" not in t and "]" not in t
    while i < len(t):
        c = t[i]
        if c == "{": depth += 1
        elif c == "}": depth -= 1
        elif c == "\\":
            m = re.match(r"\\([a-zA-Z]+)", t[i:])
            if m:
                name = m.group(1)
                if name == "left": lr += 1
                elif name == "right": lr -= 1
                elif name in REL and depth == 0 and lr == 0 and i > 0: cuts.append(i)
                i += len(m.group(0)); continue
            elif listy and t[i:i+3] == "\\,;" and depth == 0 and lr == 0:
                cuts.append(i + 3); i += 3; continue
        elif c in "=<>" and depth == 0 and lr == 0 and i > 0: cuts.append(i)
        i += 1
    if not cuts: return [t]
    parts, prev = [], 0
    for k in cuts:
        if t[prev:k].strip(): parts.append(t[prev:k]); prev = k
    parts.append(t[prev:])
    # regroupe les petits morceaux pour ne pas trop fragmenter
    out = []
    for p in parts:
        if out and (vlen(out[-1]) <= 4 or vlen(out[-1] + p) <= 14): out[-1] += p
        else: out.append(p)
    return out
INL = re.compile(r"(?<!\$)\$(?!\$)([^$]+?)\$")
def splitc(s):
    def rep(m):
        ps = split_math(m.group(1))
        return "$" + "$ $".join(ps) + "$"
    # ne pas toucher aux $$...$$
    chunks = re.split(r"(\$\$.+?\$\$)", s, flags=re.S)
    return "".join(ch if ch.startswith("$$") else INL.sub(rep, ch) for ch in chunks)
def walk(o):
    if isinstance(o, str): return fixc(splitc(o))
    if isinstance(o, list): return [walk(x) for x in o]
    if isinstance(o, dict): return {k: walk(v) for k, v in o.items()}
    return o

errs = []
ids = set()
for c in chapters:
    cid = c["id"]
    if cid in ids or not re.fullmatch(r"[a-z0-9]+", cid): errs.append(f"bad id {cid}")
    ids.add(cid)
    for k in ["title", "sub", "objectifs", "fiche", "methodes", "exos", "bilan"]:
        if k not in c: errs.append(f"{cid}: missing {k}")
    for i, e in enumerate(c["exos"]):
        t = e["type"]
        if t == "qcm" and not (0 <= e["a"] < len(e["opts"])): errs.append(f"{cid} exo{i+1}: bad qcm index")
        if t == "vf" and not isinstance(e["a"], bool): errs.append(f"{cid} exo{i+1}: vf needs bool")
        if t == "num":
            a = e["a"] if isinstance(e["a"], list) else [e["a"]]
            if len(a) != len(e.get("fields", ["x"])): errs.append(f"{cid} exo{i+1}: fields/answers mismatch")
        if "sol" not in e: errs.append(f"{cid} exo{i+1}: no sol")
        if e["lvl"] not in (1, 2, 3): errs.append(f"{cid} exo{i+1}: lvl")
    tot = sum(q["pts"] for ex in c["bilan"]["exos"] for q in ex["qs"])
    if abs(tot - 20) > 1e-9: errs.append(f"{cid}: bilan total {tot}")
    # dollar balance
    def chk(s, where):
        if isinstance(s, str) and any(ch in s for ch in '\x0c\x08\x07\x0b\r\t'): errs.append(f"{cid}: control char (non-raw string?) in {where}: {s[:50]!r}")
        if isinstance(s, str) and s.replace("$$", "").count("$") % 2: errs.append(f"{cid}: odd $ in {where}: {s[:60]}")
    def rec(o, w):
        if isinstance(o, str): chk(o, w)
        elif isinstance(o, list): [rec(x, w) for x in o]
        elif isinstance(o, dict): [rec(v, w + "." + k) for k, v in o.items()]
    rec(c, cid)

if errs:
    print("\n".join(errs)); sys.exit(1)

data = walk(dict(parts=PARTS, chapters=chapters))
js = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
tpl = open("template.html", encoding="utf-8").read()
out = tpl.replace("/*DATA*/", js)
open("../index.html", "w", encoding="utf-8").write(out)
n_ex = sum(len(c["exos"]) for c in chapters)
print(f"OK: {len(chapters)} chapitres, {n_ex} exercices, {len(out)//1024} Ko")
