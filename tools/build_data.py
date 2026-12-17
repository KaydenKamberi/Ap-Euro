#!/usr/bin/env python3
"""Build data/chNN.json from tools/src/chNN.py and validate. Usage: python3 tools/build_data.py [21 17 ...]"""
import sys, os, re, json, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
TARGET = {21: 90, 17: 60, 14: 60, 16: 60, 19: 60, 11: 45, 20: 45, 12: 40, 15: 40, 13: 35, 18: 35}
def build(n):
    path = os.path.join(HERE, "src", f"ch{n}.py")
    spec = importlib.util.spec_from_file_location(f"ch{n}", path); mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    ch = mod.CH
    errs = []
    # ids
    for i, q in enumerate(ch["questions"], 1): q["id"] = f"c{n}q{i}"
    # images (optional): tools/images/chNN.json -> [{"section": "heading substring", "src": "...", "caption": "..."}]
    imgp = os.path.join(HERE, "images", f"ch{n}.json")
    for s in ch["sections"]: s.setdefault("images", [])
    if os.path.exists(imgp):
        for im in json.load(open(imgp)):
            tgt = [s for s in ch["sections"] if im["section"].lower() in s["heading"].lower()]
            if not tgt: errs.append(f"image section not found: {im['section']}"); continue
            tgt[0]["images"].append({"src": im["src"], "caption": im["caption"]})
    tids = {t["id"] for t in ch["terms"]}
    used = set(re.findall(r"\[\[([a-z0-9_\-]+)\|", " ".join(s["text"] for s in ch["sections"]) + " " + ch.get("intro", "")))
    for u in used - tids: errs.append(f"text references unknown term {u}")
    for t in tids - used: errs.append(f"term never used in text: {t}")
    ftids = {f["id"] for f in ch["finalTopics"]}
    for f in ch["finalTopics"]:
        c = sum(1 for q in ch["questions"] if q["topic"] == f["id"])
        if c < 3: errs.append(f"final topic {f['id']} has only {c} questions")
        if f.get("term") and f["term"] not in tids: errs.append(f"final topic {f['id']} links unknown term {f['term']}")
    for q in ch["questions"]:
        if q["topic"] and q["topic"] not in ftids: errs.append(f"question topic {q['topic']} unknown")
        if q["type"] == "mc" and len(set(q["options"])) != 4: errs.append(f"duplicate options: {q['prompt'][:40]}")
    nq = len(ch["questions"]); nf = sum(1 for q in ch["questions"] if q["topic"]); nm = sum(1 for q in ch["questions"] if q["type"] == "match")
    if nq < TARGET[n]: errs.append(f"only {nq} questions, target {TARGET[n]}")
    out = dict(title=ch["title"], intro=ch.get("intro", ""), finalTopics=ch["finalTopics"], sections=ch["sections"], terms=ch["terms"], questions=ch["questions"])
    json.dump(out, open(os.path.join(ROOT, "data", f"ch{n}.json"), "w"), ensure_ascii=False, indent=1)
    print(f"ch{n}: {nq} questions ({nf} on final topics, {nm} matching), {len(ch['terms'])} terms, {len(ch['sections'])} sections, ~{sum(len(s['text'].split()) for s in ch['sections'])} lesson words")
    for e in errs: print("   !!", e)
    return not errs
if __name__ == "__main__":
    ns = [int(a) for a in sys.argv[1:]] or sorted(int(f[2:4]) for f in os.listdir(os.path.join(HERE, "src")) if re.match(r"ch\d\d\.py", f))
    ok = all([build(n) for n in ns]); sys.exit(0 if ok else 1)
