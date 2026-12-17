"""Authoring helpers. Content lives in tools/src/chNN.py; build_data.py turns it into data/chNN.json."""
import random, hashlib

def _rng(key):
    return random.Random(int(hashlib.md5(key.encode()).hexdigest()[:8], 16))

def Q(topic, prompt, correct, w1, w2, w3, expl):
    """Multiple choice. Correct answer is given first; the build shuffles the stored order (the app reshuffles every time)."""
    opts = [correct, w1, w2, w3]
    r = _rng(prompt)
    idx = list(range(4)); r.shuffle(idx)
    options = [opts[i] for i in idx]
    return dict(type="mc", topic=topic or "", prompt=prompt, options=options, answer=options.index(correct), explanation=expl)

def M(topic, prompt, pairs, expl):
    """Matching: list of (left, right) pairs."""
    return dict(type="match", topic=topic or "", prompt=prompt, pairs=[list(p) for p in pairs], explanation=expl)

def S(heading, icon, text, extra=False):
    return dict(heading=heading, icon=icon, text=text.strip(), extra=extra)

def T(id, name, what, who="", why="", outcome="", matters="", icon="", final=False):
    return dict(id=id, name=name, icon=icon, what=what, who=who, why=why, outcome=outcome, whyItMatters=matters, onFinal=final)

def FT(id, name, term=""):
    return dict(id=id, name=name, term=term)
