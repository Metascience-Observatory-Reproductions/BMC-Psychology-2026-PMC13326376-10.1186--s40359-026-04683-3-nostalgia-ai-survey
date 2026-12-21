"""Regenerate the six participant-description columns of the deposited raw-data file
(Supplementary Material 3, Nostalgia_AI_Cultural_Products_RawData.xlsx, sheet 原始数据_RawData)
from NumPy's legacy generator seeded with 342, and compare them cell by cell.

Columns: Gender, Age, Academic_Background, AI_Tool_Used, AI_Use_Frequency, AI_Familiarity
(sheet columns B-G, rows 3-293). Writes compare.csv; exits non-zero on any mismatch.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
N = 291

# ---- the generating program (one seed, draws in this order) ----------------------------
rs = np.random.RandomState(342)

gender = np.array([1] * 128 + [2] * 163)
rs.shuffle(gender)

age_18_20 = rs.choice([18, 19, 20], 97, p=[0.25, 0.35, 0.40])
age_21_23 = rs.choice([21, 22, 23], 142, p=[0.35, 0.40, 0.25])
age_24_26 = rs.choice([24, 25, 26], 52, p=[0.55, 0.30, 0.15])
age = np.concatenate([age_18_20, age_21_23, age_24_26])
rs.shuffle(age)

academic = np.array([1] * 78 + [2] * 213)
rs.shuffle(academic)

tool_used = np.array([1] * 189 + [0] * 102)
rs.shuffle(tool_used)

frequency = np.zeros(N, dtype=int)
frequency[tool_used == 1] = rs.choice([1, 2, 3, 4, 5], int(tool_used.sum()),
                                      p=[0.05, 0.20, 0.40, 0.25, 0.10])

familiarity_raw = rs.normal(4, 1.3, N)          # exact generator output
familiarity = np.clip(np.round(familiarity_raw), 1, 7).astype(int)

GEN = {
    'Gender': (gender, gender, 'cat'),
    'Age': (age, age, 'num'),
    'Academic_Background': (academic, academic, 'cat'),
    'AI_Tool_Used': (tool_used, tool_used, 'cat'),
    'AI_Use_Frequency': (frequency, frequency, 'cat'),
    'AI_Familiarity': (familiarity, familiarity_raw, 'num'),
}

# ---- compare with the transcription ------------------------------------------------------
rows = list(csv.DictReader(open(HERE / 'Nostalgia_AI_Cultural_Products_RawData.csv', encoding='utf-8')))
assert len(rows) == N
out = []
ok = {c: 0 for c in GEN}
for i, r in enumerate(rows):
    rec = {'ID': r['ID'], 'sheet_row': i + 3}
    for c, (final, raw, kind) in GEN.items():
        pub = int(r[c])
        rec[f'{c}_published'] = pub
        if kind == 'cat':
            rec[f'{c}_generated'] = int(raw[i])
            rec[f'{c}_diff'] = ''
        else:
            g = float(raw[i]) if c == 'AI_Familiarity' else int(raw[i])
            rec[f'{c}_generated'] = repr(g)
            d = pub - g
            rec[f'{c}_diff'] = '0' if d == 0 else f'{d:.2e}'
        ok[c] += int(final[i]) == pub
    out.append(rec)

with open(HERE / 'compare.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

n_bound = int(((familiarity_raw < 0.5) | (familiarity_raw >= 7.5)).sum())
print('NumPy RandomState(342): shuffle / choice / normal, one program, draws in sheet column order')
for c in GEN:
    print(f'  {c:<20} {ok[c]} of {N} cells equal')
print(f'  (AI_Familiarity = round(4 + 1.3 z), held to 1-7: {n_bound} cells at the bound)')
total = sum(ok.values())
print(f'\n{total} of {N * len(GEN)} cells reproduced (6 columns x {N} participants).')
sys.exit(0 if total == N * len(GEN) else 1)
