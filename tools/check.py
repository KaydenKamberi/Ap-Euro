#!/usr/bin/env python3
"""Quality checks for a chapter. Usage: python3 tools/check.py 21 [17 ...]
- lesson word count (target 800-1000, no extra sections)
- % of MC questions whose correct answer is the longest option (max 25%)
- banned phrasing (all of the above, always, never)
- coverage: correct-answer keywords that appear nowhere in lesson + term cards"""
import sys, os, re, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STOP = set("the a an and or of to in on for with by from as at into its it their his her was were is are be that this which who whom than then but not no more most less only over under about after before during between against".split())
def words(s): return re.findall(r"[a-z0-9']+", s.lower())
def plain(t): return re.sub(r"\[\[[a-z0-9_\-]+\|([^\]]+)\]\]", r"\1", t).replace("**", "")
def check(n):
    d = json.load(open(os.path.join(ROOT, "data", f"ch{n}.json")))
    lesson = plain(d.get("intro", "") + " " + " ".join(s["heading"] + " " + s["text"] for s in d["sections"]))
    wc = len(lesson.split())
    cards = " ".join(" ".join(str(t[k]) for k in ("name", "what", "who", "why", "outcome", "whyItMatters")) for t in d["terms"])
    known = set(words(lesson + " " + cards))
    stem = lambda w: w[:5]
    kstem = {stem(w) for w in known}
    mc = [q for q in d["questions"] if q["type"] == "mc"]
    longest = 0; issues = []
    for q in mc:
        ls = [len(o) for o in q["options"]]; c = ls[q["answer"]]
        if c >= max(ls[i] for i in range(4) if i != q["answer"]): longest += 1
        txt = (q["prompt"] + " " + " ".join(q["options"])).lower()
        if re.search(r"all of the above|none of the above|\balways\b|\bnever\b", txt): issues.append(("BANNED", q["id"], q["prompt"][:60]))
        miss = [w for w in words(q["options"][q["answer"]]) if w not in STOP and len(w) > 3 and stem(w) not in kstem]
        if miss: issues.append(("COVER?", q["id"], ", ".join(miss)))
    for q in d["questions"]:
        if q["type"] == "match":
            for a, b in q["pairs"]:
                miss = [w for w in words(a + " " + b) if w not in STOP and len(w) > 3 and stem(w) not in kstem]
                if miss: issues.append(("COVER?", q["id"], ", ".join(miss)))
    pct = 100 * longest / max(1, len(mc))
    extra = sum(1 for s in d["sections"] if s.get("extra"))
    print(f"ch{n}: lesson {wc} words | longest-correct {longest}/{len(mc)} = {pct:.0f}% | {len(d['questions'])} questions | extra sections {extra}")
    for i in issues: print("   ", *i)
    ok = 800 <= wc <= 1000 and pct <= 25 and extra == 0 and not any(i[0] == "BANNED" for i in issues)
    print("   PASS" if ok else "   FAIL")
    return ok
if __name__ == "__main__":
    sys.exit(0 if all([check(int(a)) for a in sys.argv[1:]]) else 1)
