"""Draws the two heat charts in the report from t1.json. Needs numpy, scipy and matplotlib."""
import json, os
import numpy as np
from scipy import stats
import matplotlib
matplotlib.use('svg')
import matplotlib.pyplot as plt

H = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(H + '/t1.json'))
NAMES = sorted(['avadi', 'chennai', 'coimbatore', 'cuddalore', 'dindigul', 'erode', 'hosur', 'kancheepuram', 'karur', 'kumbakonam',
                'madurai', 'nagercoil', 'salem', 'sivakasi', 'tambaram', 'tanjavur', 'thoothukudi', 'tirunelveli', 'tiruppur', 'trichy', 'vellore'])
FULL = {'tanjavur': 'Thanjavur', 'trichy': 'Tiruchirappalli'}
INK, SOFT, GRID, BLUE, ORANGE = '#191919', '#666666', '#e4e4e4', '#257de0', '#f47230'
plt.rcParams.update({'font.family': 'sans-serif', 'font.sans-serif': ['Inter', 'Arial', 'DejaVu Sans'], 'font.size': 11, 'text.color': INK,
                     'axes.edgecolor': GRID, 'xtick.color': SOFT, 'ytick.color': INK, 'svg.hashsalt': 'tn', 'axes.spines.top': False, 'axes.spines.right': False})


def save(fig, name):
    fig.savefig(f'{H}/../charts/{name}.svg', metadata={'Date': None}, facecolor='white', bbox_inches='tight')
    plt.close(fig)


# 1. Summer night trend by city, with 95% intervals and the whole-year trend
s, a = T['summern_mean'], T['annualn_mean']
rows = sorted(zip(NAMES, s['sl'], s['q'], a['sl']), key=lambda r: r[1][0])
fig, ax = plt.subplots(figsize=(7.6, 7.4))
for i, (n, v, q, w) in enumerate(rows):
    clear = q < .05
    ax.plot(v[1:3], [i, i], color=BLUE, lw=2, alpha=1 if clear else .45, solid_capstyle='round')
    ax.plot(v[0], i, 'o', ms=9, mfc=BLUE if clear else 'white', mec=BLUE, mew=2)
    ax.plot(w[0], i, 'D', ms=7, color=ORANGE, mec='white', mew=1)
ax.axvline(0, color=SOFT, lw=1)
ax.set_yticks(range(len(rows)), [FULL.get(r[0], r[0].capitalize()) for r in rows])
ax.grid(axis='x', color=GRID); ax.set_axisbelow(True); ax.tick_params(length=0)
ax.set_xlabel('°C per decade, 2003 to 2025 (bars: 95% interval for summer)', color=SOFT)
k = [plt.Line2D([], [], marker='o', ls='', ms=9, mfc=BLUE, mec=BLUE, label='Summer, clear'),
     plt.Line2D([], [], marker='o', ls='', ms=9, mfc='white', mec=BLUE, mew=2, label='Summer, not clear'),
     plt.Line2D([], [], marker='D', ls='', ms=7, color=ORANGE, label='Whole year')]
ax.legend(handles=k, loc='lower center', bbox_to_anchor=(.45, 1), ncol=3, frameon=False)
save(fig, 'summer-night-warming')
print('clear in summer:', sum(r[2] < .05 for r in rows), 'of', len(rows))

# 2. Median trend of the 21 cities by end year, whole year
ends = range(2015, 2026)
med = {k: [np.median([stats.theilslopes(m[:e - 2002], np.arange(e - 2002))[0] * 10 for m in T['annual' + k]['M']]) for e in ends] for k in ('n_mean', 'd_mean')}
fig, ax = plt.subplots(figsize=(7.6, 4))
for k, c, n in (('n_mean', BLUE, 'Night'), ('d_mean', ORANGE, 'Day')):
    ax.plot(ends, med[k], color=c, lw=2, marker='o', ms=8, mec='white', mew=2)
    ax.text(2025.25, med[k][-1], f'{n} {med[k][-1]:+.2f}'.replace('-', '−'), va='center')
ax.axhline(0, color=SOFT, lw=1); ax.grid(axis='y', color=GRID); ax.set_axisbelow(True); ax.tick_params(length=0)
ax.set_xlim(2014.7, 2026.7); ax.set_xticks([2015, 2017, 2019, 2021, 2023, 2025])
ax.set_ylabel('°C per decade', color=SOFT); ax.set_xlabel('Last year included; every trend starts in 2003', color=SOFT)
save(fig, 'trend-by-end-year')
print({k: [round(x, 2) for x in v] for k, v in med.items()})
