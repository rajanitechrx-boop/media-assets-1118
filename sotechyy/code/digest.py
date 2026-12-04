#!/usr/bin/env python3
"""Compact digest of Post_Log_sotechyy.csv so nobody reads the raw CSV.
Usage: python digest.py Post_Log_sotechyy.csv [min_views]
Score = (likes + 3*comments + 3*saves + 4*shares) per 1,000 views.
Groups with n<3 are marked '?' (lead only, not a winner or loser)."""
import csv, sys, statistics as st
from collections import defaultdict
from datetime import date

def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None

path = sys.argv[1]
minv = float(sys.argv[2]) if len(sys.argv) > 2 else 0
rows = list(csv.DictReader(open(path, encoding='utf-8')))
for r in rows:
    r['v'] = num(r.get('views'))
    r['s'] = num(r.get('score_per_1000_views'))
    if r['s'] is None and r['v']:
        g = lambda k: num(r.get(k)) or 0
        r['s'] = (g('likes') + 3 * g('comments') + 3 * g('saves') + 4 * g('shares')) / r['v'] * 1000
    r['theme'] = (r.get('theme') or 'teal/legacy').strip()
    r['cta'] = (r.get('cta_type') or 'n/a').strip()
mature = [r for r in rows if r['v'] is not None and r['v'] >= minv]
pending = [r for r in rows if r['v'] is None]
print(f"posts={len(rows)} with_metrics={len(mature)} pending={len(pending)}")

def grp(label, key):
    d = defaultdict(list)
    for r in mature:
        d[(r.get(key) or 'n/a').strip() if key not in ('theme',) else r['theme']].append(r)
    print(f"\nBY {label} (n, median views, avg score)")
    for k, v in sorted(d.items(), key=lambda kv: -st.mean(x['s'] or 0 for x in kv[1])):
        flag = '' if len(v) >= 3 else ' ?'
        print(f"  {k[:28]:28} n={len(v):2} med_views={st.median(x['v'] for x in v):7.0f} score={st.mean(x['s'] or 0 for x in v):6.1f}{flag}")

for label, key in [('FORMAT', 'format'), ('STYLE/THEME', 'theme'), ('LANG', 'lang'), ('SLIDES', 'slides'), ('HOOK', 'hook')]:
    grp(label, key)
d = defaultdict(list)
for r in mature:
    d[r['cta']].append(r)
print("\nBY CTA (n, avg score)")
for k, v in d.items():
    print(f"  {k[:28]:28} n={len(v):2} score={st.mean(x['s'] or 0 for x in v):6.1f}{'' if len(v) >= 3 else ' ?'}")

w = defaultdict(list)
for r in mature:
    try:
        y, wk, _ = date.fromisoformat(r['date']).isocalendar()
    except ValueError:
        continue
    w[(y, wk)].append(r)
print("\nWEEK OVER WEEK (ISO week: posts, total views, median views, avg score, shares, saves, comments)")
for k in sorted(w):
    v = w[k]
    t = lambda c: sum(num(x.get(c)) or 0 for x in v)
    print(f"  {k[0]}-W{k[1]:02}: n={len(v):2} views={t('views'):7.0f} med={st.median(x['v'] for x in v):6.0f} score={st.mean(x['s'] or 0 for x in v):5.1f} sh={t('shares'):3.0f} sv={t('saves'):3.0f} cm={t('comments'):3.0f}")

ranked = sorted([r for r in mature if r['s'] is not None], key=lambda r: -r['s'])
print("\nTOP 3 by score:")
for r in ranked[:3]:
    print(f"  {r['s']:6.1f} {r['v']:6.0f}v {r['date']} {r['format']} {r['theme']} | {r['topic']}")
print("BOTTOM 3 by score:")
for r in ranked[-3:]:
    print(f"  {r['s']:6.1f} {r['v']:6.0f}v {r['date']} {r['format']} {r['theme']} | {r['topic']}")
print("\nPENDING (no metrics yet):")
for r in pending:
    print(f"  {r['date']} {r['time_MYT']} {r['format']} {r['theme']} | {r['topic']}")
print("\nTOPICS USED (latest 25):", '; '.join(r['topic'] for r in rows[:25]))
