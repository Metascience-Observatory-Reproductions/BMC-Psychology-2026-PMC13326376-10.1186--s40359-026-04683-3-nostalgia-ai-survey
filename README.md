# Reproducing data in "Nostalgia proneness and acceptance of AI-designed cultural products: the mediating role of perceived authenticity and the moderating role of need for uniqueness" with a random number generator

**Summary**

- The six participant-description columns of the deposited raw-data file (`Gender`, `Age`, `Academic_Background`, `AI_Tool_Used`, `AI_Use_Frequency`, `AI_Familiarity`; 1,746 cells, all 291 participants) are reproduced exactly by one short NumPy program seeded with `np.random.seed(342)`.
- The program shuffles fixed-count arrays (128 men and 163 women; 78 design and 213 non-design students; 189 AI-tool users and 102 non-users), draws ages and usage frequencies with `choice()` at round probabilities, and draws AI familiarity as round(4 + 1.3 z) held to 1-7.
- The paper presents these as answers of 291 undergraduates to a survey "collected through the Credamo online survey platform"; it does not say that any values were generated.
- The same stream continues into the 28 questionnaire items: after 268 unused draws, each participant's 28 item responses (participants 2-291) are a linear function, rounded, of a block of 28 consecutive normal draws. The constants of that function are not recovered, so these 8,120 cells are not counted as reproduced.
- The file's counts match the paper's Table 3 exactly, but its scale statistics differ from Tables 5-7. For example, the moderation term the paper reports as B = −0.18 (p = 0.011) is 0.035 (t = 0.43) in the file.

## Paper

Hua Jia, Pinmeng Zhou, YongLi Wang. "Nostalgia proneness and acceptance of AI-designed cultural products: the mediating role of perceived authenticity and the moderating role of need for uniqueness." *BMC Psychology* 14, 951 (2026). DOI [10.1186/s40359-026-04683-3](https://doi.org/10.1186/s40359-026-04683-3); Europe PMC [PMC13326376](https://europepmc.org/article/PMC/PMC13326376).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Supplementary Material 3 of the article (`40359_2026_4683_MOESM3_ESM.zip`, linked from the article page at https://doi.org/10.1186/s40359-026-04683-3 and from Europe PMC, PMC13326376) contains `Raw Code and Date/Data/Nostalgia_AI_Cultural_Products_RawData.xlsx`. Open the sheet `原始数据_RawData`. Row 1 holds the column names and row 2 holds Chinese group labels. The reproduced cells are columns B-G (`Gender`, `Age`, `Academic_Background`, `AI_Tool_Used`, `AI_Use_Frequency`, `AI_Familiarity`), rows 3-293. `Nostalgia_AI_Cultural_Products_RawData.csv` in this repository is a transcription of the whole sheet (all 35 columns, rows 3-293, header from row 1), so you can check it against the original.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/BMC-Psychology-2026-PMC13326376-10.1186--s40359-026-04683-3-nostalgia-ai-survey.git
   cd BMC-Psychology-2026-PMC13326376-10.1186--s40359-026-04683-3-nostalgia-ai-survey
   ```
3. **Install.** You need Python 3, then:
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState` (`np.random.seed`), whose stream has not changed between NumPy versions. `scipy` is only needed for `checks.py`.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   NumPy RandomState(342): shuffle / choice / normal, one program, draws in sheet column order
     Gender               291 of 291 cells equal
     Age                  291 of 291 cells equal
     Academic_Background  291 of 291 cells equal
     AI_Tool_Used         291 of 291 cells equal
     AI_Use_Frequency     291 of 291 cells equal
     AI_Familiarity       291 of 291 cells equal
     (AI_Familiarity = round(4 + 1.3 z), held to 1-7: 2 cells at the bound)

   1746 of 1746 cells reproduced (6 columns x 291 participants).
   ```
   Success means the last line reads `1746 of 1746 ...` and the exit status is 0. The script also writes `compare.csv`, with the published value, the generated value and their difference for every cell.
5. **Check it by hand, without this repository's code.** Paste this into a plain Python session:
   ```python
   import numpy as np
   rs = np.random.RandomState(342)
   g = np.array([1]*128 + [2]*163); rs.shuffle(g)               # Gender
   rs.random_sample(291); rs.shuffle(np.arange(291))             # Age: three choice() calls, then shuffle
   rs.shuffle(np.arange(291)); rs.shuffle(np.arange(291))        # Academic_Background, AI_Tool_Used
   rs.random_sample(189)                                         # AI_Use_Frequency for the 189 users
   fam = rs.normal(4, 1.3, 291)                                  # AI_Familiarity
   print(g[:5])
   print(np.round(fam[:5], 3), np.clip(np.round(fam[:5]), 1, 7))
   ```
   It prints:
   ```
   [2 1 2 2 1]
   [4.119 5.622 3.684 4.55  1.763] [4. 6. 4. 5. 2.]
   ```
   These equal the sheet's cells B3:B7 (`Gender` 2, 1, 2, 2, 1 for IDs 1-5) and G3:G7 (`AI_Familiarity` 4, 6, 4, 5, 2).

## Dataset

The deposited workbook has one data sheet (`原始数据_RawData`, 291 rows: an ID, six participant-description columns and 28 Likert items), a codebook sheet and an item sheet. The codebook gives `Gender` "1=男, 2=女" (male, female), `Age` "18-26岁", `AI_Use_Frequency` "0=未使用, 1=极少~5=非常频繁" (0 = not used, 1 = rarely to 5 = very often) and `AI_Familiarity` "1=非常不熟悉~7=非常熟悉" (very unfamiliar to very familiar).

What the paper says these values are:

- Research design and participants: "The present study adopted a cross-sectional survey design and collected data through an online platform." and "Participants were undergraduate students enrolled at universities in Hubei Province, China, and questionnaires were distributed and collected through the Credamo online survey platform."
- Measurement instruments: "Control variables comprised 6 items covering gender (male/female), age (continuous variable), academic background (design-related/non-design-related), whether the participant had used AI creation tools (yes/no), frequency of use (5-point scale), and overall familiarity with AI technology (7-point scale)."
- Results, sample overview: "A total of 312 questionnaires were collected through the Credamo platform. After data cleaning, samples that failed the attention check item (9), samples with completion times under 3 min (7), and samples with extensive repetitive responses (5) were excluded, ultimately yielding 291 valid questionnaires with an effective response rate of 93.3%."
- Data availability: "All data generated or analysed during this study are included in this published article."

The paper's only sentences about simulation concern cited power-analysis studies ("Sample size determination was based on Xu et al.‘s simulation study on statistical power analysis and sample size planning for moderated mediation models [23]."). The ZIP also holds the authors' analysis project (Python scripts, an SPSS syntax file, an AMOS model and output tables). Its only random-number calls are the bootstrap resampling (`np.random.seed(2024)`); none of it generates data.

## Finding

```python
import numpy as np

np.random.seed(342)
n = 291

# Gender: 128 men (1) and 163 women (2), shuffled
gender = np.array([1] * 128 + [2] * 163)
np.random.shuffle(gender)

# Age: 97 aged 18-20, 142 aged 21-23 and 52 aged 24-26, each band drawn with choice(), then shuffled
age_18_20 = np.random.choice([18, 19, 20], 97, p=[0.25, 0.35, 0.40])
age_21_23 = np.random.choice([21, 22, 23], 142, p=[0.35, 0.40, 0.25])
age_24_26 = np.random.choice([24, 25, 26], 52, p=[0.55, 0.30, 0.15])
age = np.concatenate([age_18_20, age_21_23, age_24_26])
np.random.shuffle(age)

# Academic_Background: 78 design-related (1) and 213 non-design (2), shuffled
academic = np.array([1] * 78 + [2] * 213)
np.random.shuffle(academic)

# AI_Tool_Used: 189 users (1) and 102 non-users (0), shuffled
tool_used = np.array([1] * 189 + [0] * 102)
np.random.shuffle(tool_used)

# AI_Use_Frequency: 0 for non-users; users drawn 1-5 with choice()
frequency = np.zeros(n, dtype=int)
frequency[tool_used == 1] = np.random.choice([1, 2, 3, 4, 5], 189, p=[0.05, 0.20, 0.40, 0.25, 0.10])

# AI_Familiarity: normal with mean 4 and SD 1.3, rounded and held to 1-7
familiarity = np.clip(np.round(np.random.normal(4, 1.3, n)), 1, 7).astype(int)

for i in range(n):
    print(i + 1, gender[i], age[i], academic[i], tool_used[i], frequency[i], familiarity[i])
```

- **Gender, Academic_Background, AI_Tool_Used** are fixed-count arrays put in random order with `shuffle`. The counts are the paper's Table 3 counts.
- **Age** is drawn within the three age bands of Table 3 (97, 142 and 52 participants) at probabilities 0.25/0.35/0.40, 0.35/0.40/0.25 and 0.55/0.30/0.15, then shuffled.
- **AI_Use_Frequency** is 0 for the 102 non-users. For the 189 users, in sheet order, it is drawn at probabilities 0.05/0.20/0.40/0.25/0.10 for 1-5.
- **AI_Familiarity** is round(4 + 1.3 z), held to 1-7. Two draws fall outside the range and are printed at the bound.
- The draws follow the sheet's column order, from one seed. There are no gaps between the six columns.
- The paper does not say that any of these values were simulated.
- See "How to reproduce" for running and checking the program.

## Published vs generated values

<table>
<tr><th rowspan="2">ID</th><th rowspan="2">sheet row</th><th colspan="2"><code>Gender</code></th><th colspan="2"><code>Age</code></th><th colspan="2"><code>AI_Tool_Used</code></th><th colspan="2"><code>AI_Use_Frequency</code></th><th colspan="2"><code>AI_Familiarity</code></th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>1</td><td>3</td><td>2</td><td>2</td><td>19</td><td>19</td><td>1</td><td>1</td><td>5</td><td>5</td><td>4</td><td>4</td></tr>
<tr><td>2</td><td>4</td><td>1</td><td>1</td><td>22</td><td>22</td><td>0</td><td>0</td><td>0</td><td>0</td><td>6</td><td>6</td></tr>
<tr><td>3</td><td>5</td><td>2</td><td>2</td><td>22</td><td>22</td><td>0</td><td>0</td><td>0</td><td>0</td><td>4</td><td>4</td></tr>
<tr><td>4</td><td>6</td><td>2</td><td>2</td><td>25</td><td>25</td><td>0</td><td>0</td><td>0</td><td>0</td><td>5</td><td>5</td></tr>
<tr><td>5</td><td>7</td><td>1</td><td>1</td><td>23</td><td>23</td><td>1</td><td>1</td><td>2</td><td>2</td><td>2</td><td>2</td></tr>
<tr><td>6</td><td>8</td><td>1</td><td>1</td><td>22</td><td>22</td><td>1</td><td>1</td><td>3</td><td>3</td><td>4</td><td>4</td></tr>
<tr><td colspan="12" align="center">sheet rows 9-289: see <code>compare.csv</code></td></tr>
<tr><td>288</td><td>290</td><td>2</td><td>2</td><td>24</td><td>24</td><td>1</td><td>1</td><td>4</td><td>4</td><td>5</td><td>5</td></tr>
<tr><td>289</td><td>291</td><td>2</td><td>2</td><td>20</td><td>20</td><td>0</td><td>0</td><td>0</td><td>0</td><td>6</td><td>6</td></tr>
<tr><td>290</td><td>292</td><td>2</td><td>2</td><td>19</td><td>19</td><td>0</td><td>0</td><td>0</td><td>0</td><td>2</td><td>2</td></tr>
<tr><td>291</td><td>293</td><td>1</td><td>1</td><td>19</td><td>19</td><td>1</td><td>1</td><td>3</td><td>3</td><td>3</td><td>3</td></tr>
</table>

`AI_Familiarity` generated values are shown as printed (rounded, held to 1-7); `compare.csv` holds the unrounded draws. `Academic_Background` is in `compare.csv`.

## Supporting observations

`python checks.py` prints these, with the numbers:

1. **Table 3 matches the file.** All nine counts agree (for example 128/163 by gender and 97/142/52 by age band). The text's "mean participant age of 21.4 years (SD = 1.82)" compares with 21.44 and SD 2.09 in the file. `AI_Use_Frequency` is 0 in all 102 rows of non-users and 1-5 in all 189 rows of users.
2. **The choice() steps.** Within each age band, and for the frequency of the 189 users, sorting the participants by the uniform draw orders the codes with 0 violations. The cut points fall at the round cumulative probabilities listed above (for example, age 18 takes u up to 0.2366 and age 19 starts at 0.2525, around 0.25).
3. **AI_Familiarity** has mean 3.99 and SD 1.35 in the file. The paper reports no statistic for this item.
4. **The questionnaire items follow the same stream.** After the six columns, the program's stream continues with 268 draws that no column uses. Then come 291 blocks of 28 draws, one per participant, in item order (NP1-NP7, PA1-PA8, NFU1-NFU8, ACC1-ACC5). For participants 2-291, each item correlates with the draw in its own slot (r 0.64 to 0.98; NP1 0.979). The later items of a scale also follow the scale's first draw.
5. **A rounded lower-triangular linear map fits every item cell of participants 2-291.** Each item j is fitted, by linear programming, as clip(round(m_j + Σ_{k≤j} L_jk z_k)). All 8,120 cells fit, with a smallest rounding margin of 0.0068. This is the form that a Cholesky-correlated multivariate normal, rounded to the scale, produces. Negative controls fail: with the draws shifted by one participant, or taken from seed 343, 28 of 28 items cannot be fitted. With the draws shifted by one position, 25 of 28 cannot. Participant 1 (sheet row 3) does not follow the fitted maps: 15 of its 28 cells agree, and its NP items are 1-2 points lower than predicted.
6. **Table 4 and the Harman test.** Cronbach's α in the file is 0.891, 0.907, 0.864 and 0.873 (paper: 0.89, 0.91, 0.86, 0.88). The first unrotated component explains 26.97% of the variance (paper: 23.46%), and four components explain 59.42% (paper: 62.37%).
7. **Table 5 differs from the file.** The scale means in the file are 4.247, 3.773, 3.145 and 4.059 (paper: 4.26, 3.71, 3.18, 4.12). r(NP, PA) is −0.368 in the file and −0.32 in the paper; the other five correlations differ by 0.004 to 0.020.
8. **Tables 6 and 7 differ from the file**, using OLS with the paper's four controls. Path a is −0.385 (t −6.73) in the file and −0.34 (t −5.67) in the paper. Path b is 0.429 (paper 0.38). The total effect is −0.317 (paper −0.289). The PA × NFU interaction is 0.035 (t 0.43), where the paper reports −0.18 (t −2.57, p = 0.011). The index of moderated mediation is −0.0136, where the paper reports 0.061.

The authors' own output tables in the ZIP agree with the file rather than with the paper. In `output/Step3_Descriptive_Correlation.csv` the NP-PA correlation is "-0.368***". In `output/Step5_Model14_Regression.csv` the "PA×NFU (b₃)" row is B 0.03544, t 0.428, p 0.669. In `output/Step5_ModeratedMediation_Index.csv` the "Index of Moderated Mediation" is −0.01363.

## Figures

The reproduced columns (participant descriptions and AI familiarity) are not plotted in any figure of the paper. Figures 8-12 show scale-level results of the questionnaire items, which are not counted as reproduced here, so there is no figure overlay.

## Not explained

- **The constants of the questionnaire items.** The 28 items of participants 2-291 fit a rounded lower-triangular linear map of their 28 draws (observation 5). I did not recover the covariance matrix, item means and item SDs behind that map as round numbers. A common correlation within a scale, with free item means and SDs, does not fit: for the NP items, no correlation between 0.40 and 0.69 orders all seven items without violations (`checks.py`, observation 5). The fitted constants are not unique, so these 8,120 cells are reported as following the stream, not as reproduced.
- **Participant 1's questionnaire items** (sheet row 3, `NP1`-`ACC5`) do not follow the map that fits the other 290 participants. Its six participant-description cells are reproduced.
- **268 draws** of the normal stream, between `AI_Familiarity` and the item block, are not used by any column of the file. One possibility is a variable that was generated but not included in the deposited file.
- **Tables 5-7 do not match the deposited file**, while Table 3 does. In Table 4, three of the four Cronbach's α values match (observation 6); Table 8 was not compared. The deposited output tables match the file. Which data the paper's Tables 5-7 were computed from is not explained.

## Open checks

- Recover the item-level constants (a covariance or loading matrix, item means, SDs) that generate `NP1`-`ACC5` exactly, and check whether the 268 unused draws relate to them.
- I searched for no earlier version of this study (thesis, preprint or conference paper).
- The paper's Figures 8-12 were not compared with the authors' output PNGs in the ZIP.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-spreadsheet screen, 2026-12-21).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

## Technical notes

- NumPy legacy `shuffle` of 291 elements draws one bounded 32-bit integer per position, with rejection. The Gender shuffle uses 406 words, so the stream moves between word parities as the program goes on. The screen reported `AI_Familiarity` as `numpy_legacy:normal:even:w1`, draws 1004-1294. The 2,573 32-bit words before it are exactly the five steps above: the shuffles plus 291 + 189 uniform doubles for the `choice()` calls.
- The kit in `rngdetect_replay_kit/` (see Generator details) replays only the `AI_Familiarity` block. It stands in for the 2,573 earlier words with one `randint(0, 2**16)` call, which consumes a single word; that is enough to reach the same normal-stream positions. `replay.py` above runs the full program.
- Normal draws use the polar method in pairs. `AI_Familiarity` ends on the first value of a pair. The cached second value starts the 268 unused draws (1295-1562), and the item block starts at draw 1563.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Nostalgia_AI_Cultural_Products_RawData.xlsx [原始数据_RawData] G3:G293 | `np.random.seed(342)`, then `np.random.randint(0, 2**16)`, then `np.random.normal(4, 1.3, 1295)` | — | 1004–1294 | 289 of 289 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `Nostalgia_AI_Cultural_Products_RawData.csv` | the deposited sheet `原始数据_RawData`, all 35 columns, rows 3-293 |
| `replay.py` | the seed-342 program; compares the six columns cell by cell and writes `compare.csv` |
| `compare.csv` | ID, sheet row, and published / generated / diff for each of the six columns |
| `checks.py` | Table 3-7 recomputations, choice() cut points, the item-block fit and its negative controls |
| `requirements.txt` | `numpy`, `scipy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "This research did not receive any specific grant from funding agencies in the public, commercial, or not-for-profit sectors."
