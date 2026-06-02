# WI-027 — Contract Risk Flag

**Phase:** 3 (04-Jun-2026 to 10-Jun-2026)
**Priority:** P1
**Assigned to:** GitHub Copilot Coding Agent
**Governance reference:** `docs/requirements/03-execution-plan.md` — Section 13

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

Create a binary `ContractRisk` flag in `notebooks/03_feature_engineering.ipynb` indicating
whether a customer is on a month-to-month contract (high churn risk = 1).

---

## TASKS

### 1. Create `ContractRisk` flag (P0)

```python
df['ContractRisk'] = (df['Contract'] == 'Month-to-month').astype(int)
print(df['ContractRisk'].value_counts())
```

### 2. Validate churn rate differential (P0)

```python
print(df.groupby('ContractRisk')['Churn'].mean())
```

The churn rate for `ContractRisk = 1` should be substantially higher than for `= 0`.

### 3. Document rationale (P0)

Month-to-month contracts require no long-term commitment, making it easier for customers
to leave. This flag is the clearest business rule-based churn predictor in the dataset.

---

## WHAT NOT TO DO

- ❌ Do not create a risk flag for other contract types at this stage.
- ❌ Do not drop the original `Contract` column here — encoding handles that in WI-029.

---

## WHAT TO DO

- ✅ Create `ContractRisk` as binary int (0/1).
- ✅ Validate the churn rate differential.
- ✅ Commit with `feat: contract risk flag feature`.

---

## DEFINITION OF DONE

- [ ] `ContractRisk` column created with values 0 and 1
- [ ] Churn rate differential validated (Risk=1 substantially higher than Risk=0)
- [ ] Business rationale documented
- [ ] Notebook committed
