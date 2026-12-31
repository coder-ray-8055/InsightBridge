# InsightBridge — Turning Data into Business Decisions

**Ray · Workora Data Science Internship · Task 07**  
Business intelligence, data storytelling and executive reporting

![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white) ![Pandas](https://img.shields.io/badge/Pandas-Analysis-150458?logo=pandas) ![Statsmodels](https://img.shields.io/badge/Statsmodels-Forecasting-087F8C) ![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?logo=jupyter) ![PowerPoint](https://img.shields.io/badge/PowerPoint-Executive%20Deck-B7472A)

## Overview

InsightBridge translates the [SalesCast](https://github.com/coder-ray-8055/SalesCast) Task 04 forecasting analysis into a five-slide decision brief and one-page executive summary.

**Question:** Should the business use daily sales forecasts instead of a simple historical baseline to support short-term inventory and sales planning?

**Answer in short:** Holt-Winters reduced average daily forecast error by 15.1% against the seasonal naive baseline in an eight-week synthetic-data test. A controlled pilot on real sales is the next step.

## Presentation and summary

- [Five-slide executive presentation (PDF)](presentation/InsightBridge.pdf)
- [Editable PowerPoint](presentation/InsightBridge.pptx)
- [Executive summary (PDF)](reports/executive_summary.pdf) · [Editable Word version](reports/executive_summary.docx)
- [Slide plan](reports/slide_plan.md) · [Editable plan](reports/slide_plan.docx)

![Evaluation timeline](outputs/figures/dataset_timeline.png)

![Average daily forecast error](outputs/figures/model_comparison.png)

## Data and methodology

The original SalesCast dataset is synthetic Workora practice data. One row is one daily retail sales observation, with date, weekday, sales in Indian rupees, promotion and festival labels. Blank event labels indicate no recorded event.

| Partition | Dates | Records |
|---|---|---:|
| Full dataset | 1 Jan 2024 – 31 Dec 2025 | 731 |
| Historical training | 1 Jan 2024 – 5 Nov 2025 | 675 |
| Held-out evaluation | 6 Nov – 31 Dec 2025 | 56 |

Every forecast is generated at the same fixed origin from training days only. Seasonal naive repeats the last seven training values. The 28-day moving average holds the last 28-day mean constant. Holt-Winters uses additive trend and weekly additive seasonality (period 7), with the original Statsmodels default fit. Dates, hash, schema, positivity, continuity, train/test separation, forecast alignment and reference results are independently checked in the notebook.

## Results

| Model | Average absolute daily error (MAE) | Average absolute percentage difference (MAPE) |
|---|---:|---:|
| Holt-Winters | ₹6,128.58 | 10.78% |
| Seasonal Naive | ₹7,215.93 | 12.15% |
| 28-Day Moving Average | ₹14,053.96 | 29.41% |

| Baseline | Relative reduction in MAE | Absolute MAE reduction | MAPE difference |
|---|---:|---:|---:|
| Seasonal Naive | 15.07% | ₹1,087.34 | 1.37 percentage points |
| 28-Day Moving Average | 56.39% | ₹7,925.38 | 18.63 percentage points |

Relative improvement is (baseline MAE − model MAE) / baseline MAE × 100. The error reductions measure forecast performance on the evaluated days. Commercial savings and inventory outcomes were unmeasured.

[Full precision model comparison](outputs/model_comparison.csv) · [Business metrics](outputs/business_metrics.csv) · [Daily predictions](outputs/test_predictions.csv) · [Dataset summary](outputs/dataset_summary.csv)

## Recommendation

The retail operations manager should sponsor a proposed four-week pilot on real business data.

- Daily: generate forecasts and review them alongside existing planning inputs.
- Weekly: compare absolute daily misses with the current simple rule.
- Week four: assess consistent accuracy improvement and operational usefulness before wider adoption.

## Limits

The sales are made up for practice. The evaluation covers one 56-day period at a fixed forecast origin. Future business conditions may differ. MAPE of 10.78% describes the average absolute percentage difference in this evaluation. Human oversight is essential, and SKU inventory planning requires product-level demand, available stock, lead times and other operational inputs.

## Run it

From the repository directory, using Python 3.13:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m ipykernel install --sys-prefix --name insightbridge --display-name InsightBridge
python -m nbconvert --to notebook --execute --inplace --ExecutePreprocessor.kernel_name=insightbridge notebooks/business_analysis.ipynb
```

On macOS/Linux, use `source .venv/bin/activate` instead. The command starts a fresh Jupyter kernel, saves its outputs, and regenerates all four charts and four CSVs. The notebook discovers the data relative to its working directory or parent directory.

To use Google Colab, upload [business_analysis.ipynb](notebooks/business_analysis.ipynb) and [ds_daily_sales_v1.csv](data/ds_daily_sales_v1.csv) into the Files panel, install the scientific packages listed in requirements.txt if necessary, restart the runtime and choose **Run all**. Colab was not tested during local development.

To regenerate editable reports after running the notebook, execute `python generate_reports.py` from the project root. The PDFs were exported with Microsoft PowerPoint and Word. PDF verification used PyMuPDF.

## Reproducibility

Source: SalesCast commit `99b4226f9d43993a15eabc3493dce3e61f1f289b`.

Dataset SHA-256: `cd3a114200963454fa1737e52dad4871ae0720bdab67e4787253398530968c45`.

The input CSV is byte-identical to SalesCast. The notebook uses the original methodology and reproduces the source metrics; all comparison values are calculated programmatically. The requirements file records the tested versions.

## Project structure

```text
InsightBridge/
├── data/ds_daily_sales_v1.csv
├── notebooks/business_analysis.ipynb
├── outputs/
│   ├── figures/
│   │   ├── dataset_timeline.png
│   │   ├── model_comparison.png
│   │   ├── actual_vs_predicted.png
│   │   └── forecast_error_distribution.png
│   ├── model_comparison.csv
│   ├── test_predictions.csv
│   ├── business_metrics.csv
│   └── dataset_summary.csv
├── presentation/InsightBridge.pptx
├── presentation/InsightBridge.pdf
├── reports/slide_plan.md
├── reports/slide_plan.docx
├── reports/executive_summary.docx
├── reports/executive_summary.pdf
├── generate_reports.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Author

Ray · Workora Data Science Internship · Task 07

[GitHub profile](https://github.com/coder-ray-8055) · [InsightBridge repository](https://github.com/coder-ray-8055/InsightBridge)

Synthetic practice analysis for education and portfolio use.
