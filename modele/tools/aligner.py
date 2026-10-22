# Aligne cues.txt (id|texte|texte tel que la transcription l'écrit, facultatif) sur une transcription au mot près → voice-segments.json
# Usage : python3 tools/aligner.py <voix.wav> <mots.json> [tempo] [lead] [cues.txt]
# Les mots non reconnus (nombres écrits en chiffres, noms propres) sont interpolés entre deux mots reconnus.
import json, sys, re, unicodedata, difflib
wav, mots = sys.argv[1], sys.argv[2]
tempo = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
lead = float(sys.argv[4]) if len(sys.argv) > 4 else 0.5
norm = lambda s: re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode())
cues = [(l.rstrip('\n').split('|') + [None])[:3] for l in open(sys.argv[5] if len(sys.argv) > 5 else 'cues.txt', encoding='utf8') if '|' in l]  # id|texte|texte tel que la transcription l'écrit (facultatif)
toks = []  # (cue index, mot)
for i, (_, txt, alt) in enumerate(cues):
    for w in re.split(r"[\s'’-]+", alt or txt):
        if norm(w): toks.append((i, norm(w)))
W = json.load(open(mots, encoding='utf8'))
wn = [norm(w[0]) for w in W]
st = [None] * len(toks); en = [None] * len(toks)
sm = difflib.SequenceMatcher(None, [t[1] for t in toks], wn, autojunk=False)
for a, b, n in sm.get_matching_blocks():
    for k in range(n): st[a + k], en[a + k] = W[b + k][1], W[b + k][2]
known = [k for k in range(len(toks)) if st[k] is not None]
for k in range(len(toks)):
    if st[k] is not None: continue
    p = max([j for j in known if j < k], default=None); q = min([j for j in known if j > k], default=None)
    t0 = en[p] if p is not None else 0; t1 = st[q] if q is not None else W[-1][2]
    i0 = p if p is not None else -1; i1 = q if q is not None else len(toks)
    f0 = (k - i0 - 1) / (i1 - i0 - 1); f1 = (k - i0) / (i1 - i0 - 1)
    st[k], en[k] = t0 + (t1 - t0) * f0, t0 + (t1 - t0) * f1
segs = []
for i, (cid, txt, _) in enumerate(cues):
    ks = [k for k in range(len(toks)) if toks[k][0] == i]
    segs.append([cid, round(st[ks[0]], 2), round(en[ks[-1]], 2), txt])
print(f'{len(known)}/{len(toks)} mots reconnus')
old = {}
try: old = json.load(open('voice-segments.json'))
except Exception: pass
out = {'file': wav, 'tempo': tempo, 'lead': lead, 'tail': old.get('tail', 3.4), 'inserts': old.get('inserts', []), 'segments': segs}
json.dump(out, open('voice-segments.json', 'w'), ensure_ascii=False, indent=1)
for s in segs: print(f'{s[1]:7.2f} {s[2]:7.2f} {s[0]}')
