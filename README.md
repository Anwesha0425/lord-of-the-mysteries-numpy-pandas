# Lord of the Mysteries — NumPy & pandas Comprehensive Project

> *"Beyond the sealed artifacts and mystical sequences lies a world waiting to be analyzed."*

A complete Python data science learning project themed around the Chinese web novel **Lord of the Mysteries** by Cuttlefish That Loves Diving. Covers **NumPy (45 topics)** and **pandas (65 topics)** from beginner to advanced through 23 Jupyter notebooks, 6 rich datasets, and a full capstone project.

---

## 📁 Project Structure

```
numpy_pandas_project/
│
├── datasets/                          ← Synthetic LOTM datasets
│   ├── generate_datasets.py           ← Run this FIRST
│   ├── pathways.csv                   ← 22 pathways with lore + stats
│   ├── characters.csv                 ← 80 characters (+ 5 dupe rows)
│   ├── organizations.csv              ← 15 organizations
│   ├── artifacts.csv                  ← 100 sealed artifacts
│   ├── battles.csv                    ← 60 battles with dates
│   └── timeline_events.csv            ← 150 story timeline events
│
├── numpy/                             ← 9 NumPy notebooks
│   ├── 01_array_creation_and_attributes.ipynb
│   ├── 02_indexing_slicing_iteration.ipynb
│   ├── 03_operations_ufuncs_broadcasting.ipynb
│   ├── 04_shape_manipulation.ipynb
│   ├── 05_sorting_searching_sets.ipynb
│   ├── 06_linear_algebra.ipynb
│   ├── 07_random_simulations.ipynb
│   ├── 08_structured_masked_arrays.ipynb
│   └── 09_performance_advanced_indexing.ipynb
│
├── pandas/                            ← 14 pandas notebooks
│   ├── 01_series_and_dataframe.ipynb
│   ├── 02_data_loading_and_saving.ipynb
│   ├── 03_inspection.ipynb
│   ├── 04_selection_and_filtering.ipynb
│   ├── 05_data_cleaning.ipynb
│   ├── 06_transformation_and_engineering.ipynb
│   ├── 07_sorting_and_ranking.ipynb
│   ├── 08_groupby_and_aggregation.ipynb
│   ├── 09_combining_data.ipynb
│   ├── 10_pivot_operations.ipynb
│   ├── 11_time_series.ipynb
│   ├── 12_multiindex.ipynb
│   ├── 13_performance_and_categoricals.ipynb
│   └── 14_advanced_analytics.ipynb
│
└── capstone/
    └── lotm_analytics_capstone.ipynb  ← Full analytics project
```

---

## 🚀 Getting Started

### 1. Install Dependencies
```bash
pip install numpy pandas pyarrow openpyxl jupyter
```

### 2. Generate Datasets
```bash
cd datasets
python generate_datasets.py
```

### 3. Launch Jupyter
```bash
jupyter notebook
```
Open any notebook and run top-to-bottom.

---

## 📊 Datasets Reference

| File | Rows | Key Columns | Purpose |
|---|---|---|---|
| `pathways.csv` | 22 | Pathway, Sefirah, Danger_Rating, Abilities | All 22 Beyonder pathways |
| `characters.csv` | 85 | Name, Sequence, Combat_Score, Sanity, Wealth | 80 chars + 5 duplicate rows for cleaning practice |
| `organizations.csv` | 15 | Name, Faction, Influence_Score, Members_Count | Major LOTM factions |
| `artifacts.csv` | 100 | Grade, Risk_Level, Sealed_Number, Owner | Sealed artifact registry |
| `battles.csv` | 60 | Date, Participants, Winner, Casualties | Battle log (1349–1352) |
| `timeline_events.csv` | 150 | Date, Event, Impact_Score, Category | Story timeline |

> **Note:** `characters.csv` intentionally contains **5 duplicate rows** and **5% NaN values** for data-cleaning practice in notebook `pandas/05`.

---

## 📚 NumPy Curriculum

| Notebook | Topics Covered |
|---|---|
| `01` | ndarray creation (`zeros`, `ones`, `arange`, `linspace`, `eye`), attributes (`shape`, `dtype`, `ndim`, `nbytes`), type conversion |
| `02` | 1D/2D indexing, slicing with strides, boolean masking, fancy indexing, `nditer`, `ndenumerate` |
| `03` | Vectorized arithmetic, ufuncs (`log`, `sqrt`, `exp`, `clip`), broadcasting rules, statistical functions, axis operations |
| `04` | `reshape`, `ravel`, `flatten`, `.T`, `newaxis`, `expand_dims`, `squeeze`, `concatenate`, `hstack`/`vstack`/`dstack`, `split` |
| `05` | `sort`, `argsort`, `np.where`, `searchsorted`, `unique`, `bincount`, set operations (`intersect1d`, `setdiff1d`, `isin`) |
| `06` | `matmul` / `@`, `dot`, `inner`/`outer`, `eig`, `inv`, `det`, `solve`, SVD, condition number |
| `07` | `default_rng`, distributions (normal, binomial, poisson, exponential), seed management, Monte Carlo simulations |
| `08` | Structured arrays, masked arrays (`np.ma`), views vs copies, `shares_memory` |
| `09` | Dtype memory optimization, vectorization benchmarks, `np.einsum`, advanced indexing combos |

---

## 🐼 pandas Curriculum

| Notebook | Topics Covered |
|---|---|
| `01` | Series (creation, attributes), DataFrame (from dict/CSV), Index objects, MultiIndex intro |
| `02` | `read_csv` (dtype, parse_dates, usecols, chunksize), JSON, Excel, Parquet |
| `03` | `head/tail/info/describe`, `value_counts`, `unique/nunique`, `sample`, `dtypes` |
| `04` | `.loc`, `.iloc`, boolean filtering, `query()`, `isin`, `between` |
| `05` | `isna/fillna/dropna/interpolate`, `duplicated/drop_duplicates`, `.str` methods, `astype`, `to_numeric` |
| `06` | `apply`, `map`, `replace`, lambdas, `pd.cut`/`pd.qcut`, `pd.get_dummies`, feature engineering |
| `07` | `sort_values`, `sort_index`, `rank`, `nlargest`, `nsmallest` |
| `08` | `groupby`, single/multi-key, `agg` (named), `transform`, `filter`, `apply` on groups |
| `09` | `merge` (inner/left/outer), anti-join, self-join, `concat` (with keys), `join` |
| `10` | `pivot`, `pivot_table` (margins), `melt`, `crosstab` (normalize), `stack`/`unstack` |
| `11` | DatetimeIndex, `resample` (ME/QE), `rolling`, `expanding`, `diff`, `pct_change`, `shift` |
| `12` | MultiIndex creation, `.xs()`, `IndexSlice`, `swaplevel`, `sortlevel`, `stack`/`unstack` |
| `13` | `category` dtype, vectorized string vs apply benchmark, `pd.eval`, dtype optimization workflow |
| `14` | `corr`/`corrwith`/`cov`, custom rolling functions, custom `agg`, window rank, ordered Categorical |

---

## 🔮 Capstone — "Mysticism World Data Warehouse"

**`capstone/lotm_analytics_capstone.ipynb`** — 7 analytical sections:

1. **Beyonder Power Ranking** — NumPy Z-score composite metric across 4 pillars
2. **Pathway Compatibility Network** — Cosine similarity matrix + eigenvector centrality
3. **Sequence Advancement Simulator** — Monte Carlo with 50,000 simulations
4. **Artifact Risk Engine** — Statistical profiling by grade/owner/location
5. **Organization Power Dashboard** — Multi-dataset merge + pivot
6. **Klein Moretti Journey** — Time series: impact rolling avg + battle record
7. **World Summary Report** — Aggregated cross-dataset insights

---

## 🗺️ Learning Roadmap

```
Week 1: NumPy Foundations
  → NB 01 (Creation) → 02 (Indexing) → 03 (Ops & Broadcasting)

Week 2: NumPy Intermediate
  → NB 04 (Shapes) → 05 (Sorting) → 06 (Linear Algebra)

Week 3: NumPy Advanced
  → NB 07 (Random & Simulation) → 08 (Structured/Masked) → 09 (Performance)

Week 4: pandas Foundations
  → NB 01 (Series/DF) → 02 (I/O) → 03 (Inspection) → 04 (Selection)

Week 5: pandas Cleaning & Transformation
  → NB 05 (Cleaning) → 06 (Transform) → 07 (Sorting) → 08 (GroupBy)

Week 6: pandas Advanced
  → NB 09 (Combining) → 10 (Pivot) → 11 (Time Series) → 12 (MultiIndex)

Week 7: pandas Expert
  → NB 13 (Performance) → 14 (Analytics) → Capstone
```

---

## 🌟 Capstone Projects (Self-Study Ideas)
- **ML Extension**: Predict battle winners using Sequence + Combat + Danger features
- **Network Analysis**: Build a character co-occurrence graph from battles
- **Dashboard**: Create a Streamlit app with filters for the World Summary Report
- **NLP**: Extract character relationships from chapter summaries

---

*Datasets are synthetically generated based on LOTM lore. All numerical values are simulated for educational purposes.*
