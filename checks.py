"""Supporting observations for the deposited raw-data file (no rngdetect needed).

Reads Nostalgia_AI_Cultural_Products_RawData.csv (the transcribed sheet) and prints numbered
observations: the paper's Table 3-7 numbers against the file, the choice() cut points, and how
the 28 questionnaire items relate to the continuation of the seed-342 stream.
Needs numpy and scipy (for the linear programmes in observation 6).
"""

import csv
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / 'Nostalgia_AI_Cultural_Products_RawData.csv', encoding='utf-8')))
cols = list(rows[0])
D = {c: np.array([int(r[c]) for r in rows]) for c in cols}
N = len(rows)
SCALES = {'NP': [f'NP{i}' for i in range(1, 8)], 'PA': [f'PA{i}' for i in range(1, 9)],
          'NFU': [f'NFU{i}' for i in range(1, 9)], 'ACC': [f'ACC{i}' for i in range(1, 6)]}
ITEMS = sum(SCALES.values(), [])
score = {k: np.mean([D[c] for c in v], axis=0) for k, v in SCALES.items()}

# ---- 1. Table 3 ----------------------------------------------------------------------------
print('1. Table 3 (n = 291) against the file')
age = D['Age']
t3 = [('Male (Gender = 1)', 128, (D['Gender'] == 1).sum()), ('Female (Gender = 2)', 163, (D['Gender'] == 2).sum()),
      ('Age 18-20', 97, ((age >= 18) & (age <= 20)).sum()), ('Age 21-23', 142, ((age >= 21) & (age <= 23)).sum()),
      ('Age 24 and above', 52, (age >= 24).sum()),
      ('Design-related (= 1)', 78, (D['Academic_Background'] == 1).sum()),
      ('Non-design-related (= 2)', 213, (D['Academic_Background'] == 2).sum()),
      ('Used AI tools (= 1)', 189, (D['AI_Tool_Used'] == 1).sum()), ('Not used (= 0)', 102, (D['AI_Tool_Used'] == 0).sum())]
for lab, paper, f in t3:
    print(f'   {lab:<26} paper {paper:>3}   file {f:>3}')
print(f'   Age: text "mean participant age of 21.4 years (SD = 1.82)"; file mean {age.mean():.2f}, SD {age.std(ddof=1):.2f}')
fr = D['AI_Use_Frequency']
print(f'   AI_Use_Frequency is 0 in all {(fr[D["AI_Tool_Used"] == 0] == 0).sum()} rows with AI_Tool_Used = 0 '
      f'and 1-5 in all {(fr[D["AI_Tool_Used"] == 1] > 0).sum()} rows with AI_Tool_Used = 1')

# ---- 2. choice() cut points -----------------------------------------------------------------
print('\n2. The choice() steps: each code occupies one interval of the uniform draws (no order violations)')
rs = np.random.RandomState(342)
g = np.array([1] * 128 + [2] * 163)
rs.shuffle(g)
u_age = rs.random_sample(N)          # the uniforms the three age choice() calls consume
age_rs = np.random.RandomState(342)
g2 = np.array([1] * 128 + [2] * 163)
age_rs.shuffle(g2)
a = np.concatenate([age_rs.choice([18, 19, 20], 97, p=[0.25, 0.35, 0.40]),
                    age_rs.choice([21, 22, 23], 142, p=[0.35, 0.40, 0.25]),
                    age_rs.choice([24, 25, 26], 52, p=[0.55, 0.30, 0.15])])
perm = np.arange(N)
age_rs.shuffle(perm)                 # the age shuffle, applied to row indices
unshuffled = np.empty(N, int)
unshuffled[perm] = age               # the file's Age column before the shuffle
for lo, hi, vals, p in [(0, 97, [18, 19, 20], [0.25, 0.35, 0.40]), (97, 239, [21, 22, 23], [0.35, 0.40, 0.25]),
                        (239, 291, [24, 25, 26], [0.55, 0.30, 0.15])]:
    u, v = u_age[lo:hi], unshuffled[lo:hi]
    viol = int((np.diff(v[np.argsort(u)]) < 0).sum())
    bounds = '; '.join(f'{x}: u {u[v == x].min():.4f}-{u[v == x].max():.4f}' for x in vals)
    print(f'   Age {vals[0]}-{vals[-1]} ({hi - lo} rows): {viol} order violations; {bounds}; cumulative p {np.cumsum(p).round(2).tolist()}')
print(f'   (the unshuffled file Age equals the three choice() calls in {int((unshuffled == a).sum())} of {N} rows)')
rs2 = np.random.RandomState(342)
rs2.shuffle(np.array([1] * 128 + [2] * 163))   # Gender
rs2.choice([18, 19, 20], 97, p=[0.25, 0.35, 0.40]); rs2.choice([21, 22, 23], 142, p=[0.35, 0.40, 0.25])
rs2.choice([24, 25, 26], 52, p=[0.55, 0.30, 0.15]); rs2.shuffle(np.arange(N))
rs2.shuffle(np.arange(N)); rs2.shuffle(np.arange(N))   # Academic_Background, AI_Tool_Used shuffles
u_f = rs2.random_sample(189)
f_users = fr[D['AI_Tool_Used'] == 1]
viol = int((np.diff(f_users[np.argsort(u_f)]) < 0).sum())
print(f'   AI_Use_Frequency (189 users, row order): {viol} order violations; '
      + '; '.join(f'{k}: u {u_f[f_users == k].min():.4f}-{u_f[f_users == k].max():.4f}' for k in range(1, 6))
      + '; cumulative p [0.05, 0.25, 0.65, 0.9, 1.0]')

# ---- 3. AI_Familiarity ------------------------------------------------------------------------
fam = D['AI_Familiarity']
print(f'\n3. AI_Familiarity: mean {fam.mean():.2f}, SD {fam.std(ddof=1):.2f} (generator: mean 4, SD 1.3 before rounding); '
      f'counts 1-7 {[int((fam == k).sum()) for k in range(1, 8)]}. The paper reports no statistic for this item.')

# ---- 4-6. the stream after AI_Familiarity and the 28 items -------------------------------------
rs = np.random.RandomState(342)
x = np.array([1] * 128 + [2] * 163); rs.shuffle(x)
rs.choice([18, 19, 20], 97, p=[0.25, 0.35, 0.40]); rs.choice([21, 22, 23], 142, p=[0.35, 0.40, 0.25])
rs.choice([24, 25, 26], 52, p=[0.55, 0.30, 0.15]); rs.shuffle(np.arange(N))
rs.shuffle(np.arange(N)); rs.shuffle(np.arange(N)); rs.choice(5, 189, p=[0.05, 0.20, 0.40, 0.25, 0.10])
rs.normal(4, 1.3, N)
state_after_fam = rs.get_state()
gap = rs.standard_normal(268)            # 268 draws that no column of the file uses
Z = rs.standard_normal((N, 28))          # one row of 28 draws per participant
Y = np.column_stack([D[c] for c in ITEMS]).astype(float)
TOP = np.array([5 if c.startswith('NFU') else 7 for c in ITEMS])


def item_margin(j, Zm, rows_used):
    """Largest rounding margin with which item j = clip(round(m + sum_k<=j L_k z_k), 1, top) fits."""
    X = np.column_stack([np.ones(N), Zm[:, :j + 1]])
    A, b = [], []
    for i in rows_used:
        if Y[i, j] > 1:
            A.append(np.r_[-X[i], 1.0]); b.append(-(Y[i, j] - 0.5))
        if Y[i, j] < TOP[j]:
            A.append(np.r_[X[i], 1.0]); b.append(Y[i, j] + 0.5)
    p = X.shape[1]
    res = linprog(np.r_[np.zeros(p), -1.0], A_ub=np.array(A), b_ub=np.array(b),
                  bounds=[(None, None)] * p + [(None, 1)], method='highs')
    return res.x[-1], res.x[:p]


print('\n4. Correlation of each item with the draw in its own slot of the per-participant block of 28 '
      '(draws 1,563 + 28 i + j of the normal stream; participants 2-291):')
r_own = [np.corrcoef(Y[1:, j], Z[1:, j])[0, 1] for j in range(28)]
r_first = {k: [np.corrcoef(Y[1:, ITEMS.index(c)], Z[1:, ITEMS.index(v[0])])[0, 1] for c in v[1:]] for k, v in SCALES.items()}
print(f'   own draw: r {min(r_own):.2f} to {max(r_own):.2f}; first item of each scale: '
      + ', '.join(f'{k}1 {r_own[ITEMS.index(v[0])]:.3f}' for k, v in SCALES.items()))
print('   the other items of a scale also follow the draw of its first item: '
      + ', '.join(f'{k} r {min(v):.2f}-{max(v):.2f}' for k, v in r_first.items()))

rows_2_291 = range(1, N)
margins, fits = [], []
for j in range(28):
    m, coef = item_margin(j, Z, rows_2_291)
    margins.append(m); fits.append(coef)
print(f'\n5. Each item as clip(round(m_j + sum_(k<=j) L_jk z_k)) of the same participant\'s 28 draws '
      f'(a lower-triangular linear map, fitted per item by linear programming on participants 2-291):')
print(f'   all 28 items fit every one of the {28 * (N - 1)} cells; smallest rounding margin {min(margins):.4f} '
      f'(item {ITEMS[int(np.argmin(margins))]}), largest {max(margins):.4f}')
pred0 = [int(np.clip(np.round(fits[j][0] + fits[j][1:] @ Z[0, :j + 1]), 1, TOP[j])) for j in range(28)]
agree0 = sum(int(p == y) for p, y in zip(pred0, Y[0]))
print(f'   participant 1 (sheet row 3) does not follow the fitted maps: {agree0} of 28 cells agree; '
      f'NP {Y[0, :7].astype(int).tolist()} vs {pred0[:7]}, PA {Y[0, 7:15].astype(int).tolist()} vs {pred0[7:15]}')
m_all, _ = item_margin(0, Z, range(N))
print(f'   with participant 1 included, NP1 alone no longer fits (margin {m_all:.3f})')
print('   negative controls (same fit, other draws; a negative margin means the item cannot be fitted):')
ctrl = {'draws shifted by one participant': np.roll(Z, -1, axis=0),
        'draws shifted by one position': np.r_[Z.ravel()[1:], 0.0].reshape(N, 28),
        'seed 343, same layout': np.random.RandomState(343).standard_normal((N, 28)),
        'the 268 unused draws + start of block': np.r_[gap, Z.ravel()][:N * 28].reshape(N, 28)}
for lab, Zc in ctrl.items():
    mm = [item_margin(j, Zc, rows_2_291)[0] for j in range(28)]
    print(f'     {lab:<40} {sum(1 for v in mm if v < 0)} of 28 items do not fit (median margin {np.median(mm):+.3f})')
best = None
for r in np.arange(0.40, 0.695, 0.01):
    C = np.full((7, 7), r); np.fill_diagonal(C, 1.0)
    X = Z[1:, :7] @ np.linalg.cholesky(C).T
    v = sum(int((np.diff(Y[1:, j][np.argsort(X[:, j])]) < 0).sum()) for j in range(7))
    best = (v, r) if best is None or v < best[0] else best
print(f'   one common correlation r for all NP items (any item means and SDs): best r {best[1]:.2f} still leaves '
      f'{best[0]} order violations over NP1-NP7 (r tried 0.40-0.69 in steps of 0.01)')
print('   The constants of the fitted maps are not unique and not recovered as round numbers (see README, Not explained).')

print(f'\n6. Stream bookkeeping: after AI_Familiarity the program draws 268 standard normals that no '
      f'column uses, then the {N} x 28 block. (first unused draw {gap[0]:.4f}, last {gap[-1]:.4f})')

# ---- 7. Table 4 and Harman test ---------------------------------------------------------------
print('\n7. Table 4 (Cronbach alpha) and the Harman test against the file')
paper_alpha = {'NP': 0.89, 'PA': 0.91, 'NFU': 0.86, 'ACC': 0.88}
for k, v in SCALES.items():
    M = np.column_stack([D[c] for c in v]).astype(float)
    kk = M.shape[1]
    alpha = kk / (kk - 1) * (1 - M.var(axis=0, ddof=1).sum() / M.sum(axis=1).var(ddof=1))
    print(f'   {k:<4} alpha: paper {paper_alpha[k]:.2f}, file {alpha:.3f}')
ev = np.sort(np.linalg.eigvalsh(np.corrcoef(Y.T)))[::-1]
print(f'   first unrotated component: paper 23.46% of variance, file {100 * ev[0] / 28:.2f}%; '
      f'four components: paper 62.37%, file {100 * ev[:4].sum() / 28:.2f}%')

# ---- 8. Table 5 -----------------------------------------------------------------------------
print('\n8. Table 5 (scale means, SDs, correlations) against the file')
paper_m = {'NP': (4.26, 1.13), 'PA': (3.71, 1.19), 'NFU': (3.18, 0.76), 'ACC': (4.12, 1.28)}
for k in SCALES:
    print(f'   {k:<4} M paper {paper_m[k][0]:.2f} file {score[k].mean():.3f};  SD paper {paper_m[k][1]:.2f} file {score[k].std(ddof=1):.3f}')
paper_r = {('NP', 'PA'): -0.32, ('NP', 'NFU'): -0.09, ('NP', 'ACC'): -0.29,
           ('PA', 'NFU'): 0.11, ('PA', 'ACC'): 0.43, ('NFU', 'ACC'): 0.24}
for (p, q), r in paper_r.items():
    print(f'   r({p},{q}) paper {r:+.2f} file {np.corrcoef(score[p], score[q])[0, 1]:+.3f}')

# ---- 9. Tables 6 and 7 ------------------------------------------------------------------------
print('\n9. Tables 6 and 7 (OLS with the paper\'s controls: female, age, design background, AI tool use)')
ctl = np.column_stack([(D['Gender'] == 2), D['Age'], (D['Academic_Background'] == 1), D['AI_Tool_Used']]).astype(float)


def ols(y, X):
    X = np.column_stack([np.ones(len(y)), X])
    b = np.linalg.lstsq(X, y, rcond=None)[0]
    e = y - X @ b
    se = np.sqrt(np.diag(e @ e / (len(y) - X.shape[1]) * np.linalg.inv(X.T @ X)))
    return b[1:], se[1:]


NPs, PA, NFU, ACC = score['NP'], score['PA'], score['NFU'], score['ACC']
ba, sa = ols(PA, np.column_stack([NPs, ctl]))
bc, sc = ols(ACC, np.column_stack([NPs, ctl]))
bb, sb = ols(ACC, np.column_stack([NPs, PA, ctl]))
print(f'   path a  NP->PA : paper B -0.34 (t -5.67); file B {ba[0]:.3f} (t {ba[0] / sa[0]:.2f})')
print(f'   path c\' NP->ACC: paper B -0.16 (t -2.67); file B {bb[0]:.3f} (t {bb[0] / sb[0]:.2f})')
print(f'   path b  PA->ACC: paper B  0.38 (t 6.33);  file B {bb[1]:.3f} (t {bb[1] / sb[1]:.2f})')
print(f'   total c        : paper B -0.289;          file B {bc[0]:.3f};  a x b: paper -0.129, file {ba[0] * bb[1]:.3f}')
PAc, NFUc = PA - PA.mean(), NFU - NFU.mean()
b14, s14 = ols(ACC, np.column_stack([NPs, PAc, NFUc, PAc * NFUc, ctl]))
print(f'   Model 14 M x W : paper B -0.18 (t -2.57, p 0.011); file B {b14[3]:.3f} (t {b14[3] / s14[3]:.2f})')
print(f'   Model 14 W     : paper B  0.28 (t 3.11);  file B {b14[2]:.3f} (t {b14[2] / s14[2]:.2f})')
print(f'   index of moderated mediation a x b3: paper 0.061; file {ba[0] * b14[3]:.4f}')
