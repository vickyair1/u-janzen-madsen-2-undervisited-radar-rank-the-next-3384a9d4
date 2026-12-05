import json, math, os, base64

# Distilled GBM: 60 depth-3 trees, thresholds int16 x200, leaves 6-bit per-tree scale.
F0 = -3.542061457811568
LR = 0.12
_B64 = (
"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"
)

def _decode():
    raw = base64.b64decode(_B64)
    pos = [0]
    def parse(scale):
        b = raw[pos[0]]
        pos[0] += 1
        if b & 0x80:
            return ((b & 0x3F) - 32) / 31 * scale
        tv = int.from_bytes(raw[pos[0]:pos[0] + 2], "little", signed=True)
        pos[0] += 2
        return (b, tv / 200.0, parse(scale), parse(scale))
    trees = []
    while pos[0] < len(raw):
        scale = int.from_bytes(raw[pos[0]:pos[0] + 2], "little") / 1000.0
        pos[0] += 2
        trees.append(parse(scale))
    return trees

TREES = _decode()

def avg(xs):
    return sum(xs) / len(xs) if xs else 0.0

def slope_of(a):
    if len(a) < 3:
        return 0.0
    n = len(a)
    xs = list(range(n))
    ys = [math.log1p(x) for x in a]
    mx = sum(xs) / n
    my = sum(ys) / n
    den = sum((x - mx) ** 2 for x in xs)
    if den == 0:
        return 0.0
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / den

def week_feats(games):
    est = [g for g in games if g["visits"] >= 25000]
    def dr(gs):
        if not gs:
            return 1.0
        n = len(gs[0]["daily_visits"])
        k = 3 if n >= 9 else 2
        a = sum(sum(g["daily_visits"][:k]) for g in gs)
        b = sum(sum(g["daily_visits"][-k:]) for g in gs)
        return (b / a) if a else 1.0
    return dr(est), dr(games)

def feats(g, ed, dr):
    dv = g["daily_visits"]
    n = len(dv)
    first = next((i for i, x in enumerate(dv) if x > 0), n)
    act = dv[first:]
    la = len(act)
    last3 = avg(dv[-3:])
    prev3 = avg(dv[-6:-3]) if n >= 6 else last3
    last7 = avg(dv[-7:])
    prev7 = avg(dv[-14:-7]) if n >= 14 else last7
    last2 = avg(dv[-2:])
    last5 = avg(dv[-5:])
    slope = slope_of(act)
    slope7 = slope_of(act[-7:])
    slope10 = slope_of(act[-10:])
    med = sorted(act)[la // 2] if la else 0
    spike = (dv[-1] / med) if med > 0 else 1.0
    sact = sum(act) if act else 0
    maxshare = (max(act) / sact) if sact > 0 else 0.0
    consist = (sum(1 for x in dv[-7:] if x >= 0.5 * last3) / min(7, n)) if last3 > 0 else 0.0
    fav = g["favorites"] / g["visits"] if g["visits"] else 0.0
    need = (100000 - g["visits"]) / 30.0
    r = math.exp(max(-0.15, min(0.30, slope7)))
    proj = g["visits"] + last3 * sum(r ** t for t in range(1, 31))
    return [
        math.log1p(g["visits"]),
        math.log1p(last3), math.log1p(last7), math.log1p(last2), math.log1p(last5),
        math.log(need / max(last3, 1.0)),
        math.log(need / max(last7, 1.0)),
        math.log(need / max(last2, 1.0)),
        slope, slope7, slope10,
        math.log((last3 + 1) / (prev3 + 1)), math.log((last7 + 1) / (prev7 + 1)),
        math.log((last2 + 1) / (last3 + 1)),
        min(spike, 20.0), maxshare, consist,
        fav, g["avg_session_min"],
        min(g["days_since_release"], 60), la,
        math.log1p(dv[-1]), math.log1p(max(act) if act else 0),
        ed, dr,
        fav * g["avg_session_min"],
        slope * math.log1p(last3),
        math.log(proj / 100000.0),
    ]

def tp(node, x):
    while isinstance(node, tuple):
        node = node[2] if x[node[0]] <= node[1] else node[3]
    return node

def predict(x):
    s = F0 + LR * sum(tp(t, x) for t in TREES)
    return 1.0 / (1.0 + math.exp(-s))

W = [1 / math.log2(i + 2) for i in range(10)]
D = [sum(W[:m]) for m in range(11)]
BARS = (0.2, 0.4, 0.6)

def bprior(ed):
    if ed < 0.93:
        return {0: 0.85, 2: 0.06, 3: 0.05, 4: 0.04}
    if ed < 1.06:
        return {0: 0.05, 2: 0.33, 3: 0.37, 4: 0.25}
    if ed < 1.20:
        return {0: 0.02, 4: 0.20, 5: 0.25, 6: 0.20, 7: 0.20, 8: 0.13}
    return {10: 1.0}

def pick_bar(sc, ed):
    prior = bprior(ed)
    ps = [p for p, _ in sc]
    best_k, best_v = 0, prior.get(0, 0.0) * len(BARS)
    for k in range(1, min(10, len(sc)) + 1):
        v = 0.0
        for mask in range(1 << k):
            prob = 1.0
            earned = 0.0
            for i in range(k):
                if mask >> i & 1:
                    prob *= ps[i]
                    earned += W[i]
                else:
                    prob *= (1 - ps[i])
            if prob < 1e-12:
                continue
            for b, pb in prior.items():
                if b == 0:
                    continue
                s = earned / D[max(k, min(b, 10))]
                v += prob * pb * sum(1 for bar in BARS if s >= bar)
        if v > best_v:
            best_v, best_k = v, k
    return [g for _, g in sc[:best_k]]

def solve(snap):
    games = snap["games"]
    ed, dr = week_feats(games)
    elig = [g for g in games if g["visits"] < 25000]
    sc = [(predict(feats(g, ed, dr)), g["id"]) for g in elig]
    sc.sort(key=lambda z: (-z[0], z[1]))
    return pick_bar(sc, ed)

def main():
    os.makedirs("/output", exist_ok=True)
    try:
        names = sorted(f for f in os.listdir("/input") if f.endswith(".in"))
    except Exception:
        names = []
    for name in names:
        cid = name[:-3]
        try:
            with open(os.path.join("/input", name), "r", encoding="utf-8") as fh:
                snap = json.load(fh)
            picks = solve(snap)
        except Exception:
            picks = []
        with open(os.path.join("/output", cid + ".out"), "w", encoding="utf-8") as fh:
            fh.write(json.dumps({"ranked": picks}))

if __name__ == "__main__":
    main()
