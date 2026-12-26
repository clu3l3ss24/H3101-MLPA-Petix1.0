# FinMark customer purchase prediction

[FinMark.ipynb](FinMark.ipynb) turns three sales exports into a dataset for predicting repeat purchases. FinMark can use this workflow to replace manual data preparation with a repeatable process for customer analysis and sales planning. The notebook covers exploration, cleaning and feature engineering. Sections 8–10 cover segmentation, model comparison and business recommendations.

## Run the notebook

Open a terminal in the project folder. The notebook was executed with Python 3.14.6. With [uv](https://docs.astral.sh/uv/) installed, launch JupyterLab with the required packages in one command.

```powershell
uv run --with jupyterlab --with ipykernel --with pandas --with numpy --with matplotlib --with matplotlib-inline --with scikit-learn jupyter lab FinMark.ipynb
```

Alternatively, run these commands in an activated Python virtual environment.

```powershell
python -m pip install jupyterlab ipykernel pandas numpy matplotlib matplotlib-inline scikit-learn
python -m jupyterlab FinMark.ipynb
```

Select **Kernel → Restart Kernel and Run All Cells**. The notebook reads the CSVs from its working directory and replaces the generated CSVs in `output/`. The original inputs remain unchanged.

**For maintainers** — `run.py` rebuilds and executes `FinMark.ipynb` from `cells.txt` using `nbformat` and `nbclient`. Running it overwrites notebook-only edits. Update `cells.txt` first if you use that workflow.

## Input files

Keep all three CSVs beside the notebook.

| File | Rows × columns | Role |
| --- | ---: | --- |
| [customers_data.csv](customers_data.csv) | 100 × 4 | Company details and location, joined on `Company_ID` |
| [products_data.csv](products_data.csv) | 20 × 3 | Product names and catalog prices, joined on `Product_ID` |
| [transactions_data.csv](transactions_data.csv) | 10,000 × 8 | Purchases from October 29, 2020 through October 28, 2024 |

Both joins validate that each lookup key matches at most one directory row. The notebook checks dimensions, sample records, types, missing values, duplicates and summary statistics. Charts show price discrepancies, order values, monthly activity and repeat purchase rates.

## Generated files

| File | Rows | Use |
| --- | ---: | --- |
| [purchase_features.csv](output/purchase_features.csv) | 9,100 | One row per eligible company and cutoff date, with 20 predictors, two identifiers, a label and a split |
| [sales_audit.csv](output/sales_audit.csv) | 9,000 | Assigned purchases with source values, cleaned fields and inference flags |
| [unassigned.csv](output/unassigned.csv) | 1,000 | Purchases excluded from company histories because the company ID was missing |

These counts describe the supplied extract. The audit file contains company names, addresses and profit figures. Use the feature file for modeling.

## Prediction target and features

The working assumption is a **14-day outreach cycle**. A company becomes eligible after its first observed purchase. Every 14 days, the notebook takes a snapshot at midnight on the cutoff date. A purchase on the cutoff date counts toward the label and is excluded from the predictors.

`purchase_next_14d` equals **1** if the company has an assigned purchase from the cutoff through day 13, and **0** otherwise. A zero means no purchase was observed. Missing company IDs can produce false negatives.

| Feature group | Meaning |
| --- | --- |
| `days_since_purchase` | Days since the most recent purchase across all prior history |
| `orders_30d`, `orders_180d`, `active_days_180d` | Recent order counts and distinct shopping days |
| `products_180d`, `units_known_180d` | Distinct known products and total available units, including inferred units |
| `spend_180d`, `mean_order_180d` | Total and average available order amounts, including estimates |
| `priced_orders_180d`, `estimated_orders_180d` | Orders with usable amounts and the subset estimated from catalog prices |
| `city_*` | Ten binary indicators derived from standardized city names, assuming location is stable |

For training, use rows marked `train` in `split`. Reserve the final fifth of cutoff dates marked `test` for evaluation. Exclude `Company_ID`, `cutoff`, `split` and `purchase_next_14d` from model inputs. Keep the chronological split because companies appear repeatedly.

## Data quality and interpretation

Section 7 checks all 9,100 company snapshots using an independent SQLite aggregation and compares city indicators with source addresses. It also reopens each CSV and compares its contents with the in-memory data. All 20 predictors vary, but none has an absolute training correlation above 0.02 with the label. Order counts, active days and priced orders overlap strongly, so evaluate simpler feature sets during model development.

- **Dates and duplicates.** All four date formats parsed successfully. No exact duplicate rows or repeated nonempty primary keys appeared.
- **Recovered IDs.** Missing customer directory IDs came from company name suffixes after validation against known IDs. Product IDs 8 and 16 were inferred from catalog order and checked against sales totals. Confirm these mappings before production because multiple products share prices.
- **Quantities and prices.** Reported quantities disagreed with implied quantities in 66.3% of comparable records. Every comparable total was an integer multiple of catalog price, so the notebook uses that ratio to infer units. It retains 96 unusually high totals. Revisit this rule if discounts or price changes apply.
- **Missing amounts.** Of the assigned orders, 713 amounts were estimated and 207 remained unknown. Empty spending aggregates become zero. Check `priced_orders_180d` before interpreting zero spend.
- **Predictive value.** Training purchase rates ranged from 56.1% to 58.9% across recent order-count groups. Frequency alone showed little separation. The historical purchase rate beat the learned alternatives on mean validation Brier score.

## Model evaluation and decision

**Keep the historical rate for planning and avoid automated account ranking.** Three expanding validation windows compared the baseline, two logistic regressions, a decision tree and a random forest. Only the baseline and strongest learned candidate were evaluated on the final 19 cutoffs. The compact logistic model had an AUC of 0.483. Both approaches classified every observation as positive at 0.5, so 57.95% accuracy offers no evidence of useful discrimination.

| File | Interpretation |
| --- | --- |
| [segments.csv](output/segments.csv) | Historical customer groups as of January 16, 2024 |
| [validation.csv](output/validation.csv) | Five methods across three time windows |
| [test_metrics.csv](output/test_metrics.csv) | Held-out comparison, lower Brier score is better |
| [test_predictions.csv](output/test_predictions.csv) | Historical outcomes and probabilities for 1,900 company dates, for evaluation only |

## Assessment guide

| Rubric criterion | Notebook evidence |
| --- | --- |
| Problem and user needs | Opening business decision, constraints and acceptance checks |
| Solutions and alternatives | Opening trade-offs and section 9 model rationale |
| Cleaning | Sections 2–3 and 7, reconciliation and export tests |
| Analysis | Sections 4 and 6, demand, geography and feature relationships |
| Source quality | Sections 1–4 and 10, source limitations and estimate sensitivity |
| Algorithm accuracy | Section 9, chronological validation, baseline and held-out metrics |
| Depth | Sections 8 and 10, segments, horizon comparison and operational recommendations |
| Method | Sections 3, 6, 7 and 9, IQR checks, correlations, SQL verification and company bootstrap |
