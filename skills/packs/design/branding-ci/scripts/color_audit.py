#!/usr/bin/env python3
"""Brand palette audit: WCAG contrast, CIE76 dE, deuteranopia-simulated dE.

Usage:
  python color_audit.py --bg "#1B1717" "#1FB854" "#5AA9E6" ...   # each vs bg + all pairs
  python color_audit.py --pair "#1FB854:#FFFFFF" --pair "#CAC9C9:#1B1717"
  python color_audit.py --alpha "#CAC9C9:#1B1717:0.7"              # blended text contrast
  python color_audit.py --bg "#1B1717" --search fixed1,fixed2 "a1|a2" "b1|b2" ...
      # pick one option per slot maximizing min deuteranopia dE, all >=4.5:1 on bg
Stdlib only. Deuteranopia = Machado et al. 2009, severity 1.0 (approximate).
"""
import argparse, itertools, math

def hx(h):
    h = h.strip().lstrip('#'); return [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
def lin(c): return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
def gam(c): return 12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055
def lum(h):
    r, g, b = [lin(c) for c in hx(h)]; return 0.2126 * r + 0.7152 * g + 0.0722 * b
def contrast(a, b):
    x, y = sorted([lum(a), lum(b)], reverse=True); return round((x + 0.05) / (y + 0.05), 2)
def blend(fg, bg, a):
    return '#' + ''.join('%02X' % round((a * f + (1 - a) * b) * 255) for f, b in zip(hx(fg), hx(bg)))
def lab(h):
    r, g, b = [lin(c) for c in hx(h)]
    X = (0.4124 * r + 0.3576 * g + 0.1805 * b) / 0.95047
    Y = 0.2126 * r + 0.7152 * g + 0.0722 * b
    Z = (0.0193 * r + 0.1192 * g + 0.9505 * b) / 1.08883
    f = lambda t: t ** (1 / 3) if t > 0.008856 else 7.787 * t + 16 / 116
    return (116 * f(Y) - 16, 500 * (f(X) - f(Y)), 200 * (f(Y) - f(Z)))
def dE(a, b): return round(math.dist(lab(a), lab(b)), 1)
M = [[0.367322, 0.860646, -0.227968], [0.280085, 0.672501, 0.047413], [-0.011820, 0.042940, 0.968881]]
def deut(h):
    v = [lin(c) for c in hx(h)]
    o = [max(0, min(1, sum(M[i][j] * v[j] for j in range(3)))) for i in range(3)]
    return '#' + ''.join('%02X' % round(gam(c) * 255) for c in o)

def main():
    p = argparse.ArgumentParser()
    p.add_argument('colors', nargs='*')
    p.add_argument('--bg')
    p.add_argument('--pair', action='append', default=[])
    p.add_argument('--alpha', action='append', default=[])
    p.add_argument('--search', help='comma list of fixed colors; positional args become "opt|opt" slots')
    a = p.parse_args()
    for pr in a.pair:
        f, b = pr.split(':'); print(f'{f} on {b}: {contrast(f, b)}:1')
    for pr in a.alpha:
        f, b, al = pr.split(':'); m = blend(f, b, float(al))
        print(f'{f}@{al} on {b} -> {m}: {contrast(m, b)}:1')
    if a.search:
        fixed = [[c] for c in a.search.split(',') if c]
        slots = fixed + [s.split('|') for s in a.colors]
        best = None
        for combo in itertools.product(*slots):
            if a.bg and min(contrast(c, a.bg) for c in combo) < 4.5: continue
            m = min(dE(deut(x), deut(y)) for x, y in itertools.combinations(combo, 2))
            if best is None or m > best[0]: best = (m, combo)
        print('best min deut dE:', best); return
    cs = a.colors
    if a.bg:
        for c in cs: print(f'{c} vs bg {a.bg}: {contrast(c, a.bg)}:1  L*={round(lab(c)[0])}')
    for x, y in itertools.combinations(cs, 2):
        print(f'{x} vs {y}: contrast {contrast(x, y)}:1  dE {dE(x, y)}  deut-dE {dE(deut(x), deut(y))}')

if __name__ == '__main__':
    main()
