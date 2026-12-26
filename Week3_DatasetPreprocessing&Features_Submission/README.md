# FinMark | Week 3 preprocessing and feature engineering

Start with [the executed notebook](preprocessing_feature_engineering.ipynb). Sections 1–7 cover preparation and validation. Sections 8–10 cover segmentation, model evaluation and recommendations.

| File | Contents |
| --- | --- |
| [Preprocessed transactions](finmark_preprocessed_dataset.csv) | 9,000 assigned sales with cleaned units, amounts and audit flags. Unresolved source values remain blank. |
| [Engineered features](finmark_engineered_features.csv) | 9,100 company snapshots with 20 complete predictors, identifiers, a 14-day purchase label and a chronological split |
| [Unassigned transactions](finmark_unassigned_transactions.csv) | 1,000 records with no company ID, excluded from customer histories |
| [Customer segments](finmark_customer_segments.csv) | 100 companies grouped by recency, frequency and spending |
| [Model validation](finmark_model_validation.csv) | Five approaches across three validation periods |
| [Test metrics](finmark_test_metrics.csv) | Baseline and compact logistic regression on later dates |
| [Test predictions](finmark_test_predictions.csv) | 1,900 historical predictions for evaluation only. Ranking did not improve on the baseline. |

To reproduce the results, clone the repository and follow the [environment setup](../README.md). Open this folder's notebook in Jupyter and run all cells. It reads the three original CSVs from the repository root and regenerates the seven CSVs here. Keep the parent directory structure intact.
