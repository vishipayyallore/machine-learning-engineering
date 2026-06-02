# WI-044 — Consolidated Notebook

**Phase:** 5 (18-Jun-2026 to 24-Jun-2026)
**Priority:** P0
**Assigned to:** GitHub Copilot Coding Agent
**Governance reference:** `docs/requirements/03-execution-plan.md` — Sections 31, 32

---

## 🚨 GOVERNANCE INSTRUCTION (READ FIRST)

Before executing any task in this work item, the agent **MUST**:

1. Read `docs/requirements/03-execution-plan.md` in full.
2. Use it as the single source of truth for sequencing, validation depth, commit discipline,
   branch strategy, reproducibility rules, and delivery behavior.
3. Cross-reference every decision against the relevant section before acting.

**Do not proceed without reading `03-execution-plan.md` first.**

---

## MISSION

Create `notebooks/final_consolidated.ipynb` — a clean, end-to-end notebook that a
reader can execute from top to bottom without errors. This is the primary academic
submission artifact. Structure must follow the 12 ML-workflow notebook sections
defined below.

> **Schema note:** This is intentionally a *different* 12-section schema from the
> institutional "Recommended Notebook Structure" in `docs/requirements/Project_Guidace.docx`
> §5. The institutional 12-section schema is preserved in the **report**
> (`reports/final-report-outline.md` / WI-008 / WI-048). The notebook uses an
> ML-workflow ordering optimized for end-to-end execution; the report uses the
> institutional academic ordering. WI-048A documents the rationale.

---

## TASKS

### 1. Create the notebook skeleton with the 12 ML-workflow sections (P0)

Structure the notebook with the following 12 H2 section headers in order
(ML-workflow schema; see schema note above for why this differs from the
institutional report schema):

```markdown
## 1. Introduction and Business Context
## 2. Dataset Description
## 3. Exploratory Data Analysis
## 4. Data Preprocessing
## 5. Feature Engineering
## 6. Train-Test Split and Scaling
## 7. Baseline Model
## 8. Model Comparison
## 9. Hyperparameter Tuning
## 10. Best Model Selection
## 11. Business Interpretation
## 12. Conclusions and Recommendations
```

### 2. First cell: imports and constants (P0)

```python
# Standard imports — all dependencies defined here
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score,
    f1_score, roc_auc_score, classification_report,
    ConfusionMatrixDisplay, RocCurveDisplay, confusion_matrix,
)
import joblib
import warnings
warnings.filterwarnings('ignore')

RANDOM_STATE = 42
DATA_PATH = Path("../data/03-processed/telco_features.csv")
FIGURES_PATH = Path("../reports/figures")
MODELS_PATH = Path("../models")
```

### 3. Final cell: execution confirmation (P0)

```python
print("Notebook execution complete.")
```

### 4. Section narratives (P0)

Each section must have a markdown cell with 2–3 sentences describing:
- What this section does.
- Why it is necessary.

---

## CONSTRAINTS

- 🚨 `RANDOM_STATE = 42` defined once in the first cell, reused throughout.
- 🚨 No cross-notebook variable dependencies — every variable must be defined within this notebook.
- Final cell must print `Notebook execution complete.`

---

## DEFINITION OF DONE

- [ ] `notebooks/final_consolidated.ipynb` created
- [ ] All 12 ML-workflow section headers present in order (see WI-048A for schema rationale)
- [ ] First cell has all imports and `RANDOM_STATE = 42`
- [ ] Final cell prints execution confirmation
- [ ] Notebook runs clean (Kernel Restart → Run All)
- [ ] Notebook committed
