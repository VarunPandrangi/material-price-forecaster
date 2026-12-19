# Material Price Forecaster

[Workflow overview](#workflow-overview) · [Quick check](#quick-check)

A Streamlit dashboard that turns historical material-price spreadsheets into a chart, a list of large price changes, and one- and three-month baseline forecasts. The app opens with a synthetic polypropylene example and runs locally without an API key.

![Material Price Forecaster showing price outlook and baseline comparison](docs/screenshots/readme-preview.jpg)

[3D price view](docs/screenshots/price-in-depth.jpg) plots price, time, and change from the previous month. Drag the chart or use the arrow keys to rotate it.

## Run locally

Requires Python 3.11 or 3.12.

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open `http://localhost:8501`. Adjust the change threshold or upload an `.xlsx` or `.xls` workbook. In **Price outlook**, toggle the last-price baseline to compare it with the trend. **Download forecast CSV** exports both projections for further analysis.

![Switch the baseline on or off, then open the backtest.](docs/screenshots/material.gif)

## Workbook format

Use one worksheet per category and one row per material. Use a **Description**, **Name**, or **Material** column and dates as the price-column headers. Dates can be Excel dates, `DD.MM.YYYY`, or `YYYY-MM-DD`. Prices are numeric values in INR.

| Description | 31.01.2025 | 28.02.2025 | 31.03.2025 |
| --- | ---: | ---: | ---: |
| Polypropylene | 96 | 98 | 109 |

The baseline uses the last observed price in each month and carries it forward through missing months. With at least three observed months it fits Holt's linear trend. Short or constant series use the last observed price. Thresholds compare consecutive observations, so a gap in the workbook can make a change span several months.

## Optional DeepSeek commentary

Set `DEEPSEEK_API_KEY` in your environment or in `.streamlit/secrets.toml`. A request sends the selected material name, its price history, and the baseline to DeepSeek. The generated text describes possible explanations and contains no live market verification. The chart, baseline, and volatility table remain available without the service.

## Review a forecast before using it

Select **1 month** or **3 months** in **Backtest**. Each row shows the issue month, forecast month and method. The calculation uses only data available through the issue month. Compare forecast MAE with last-price MAE in INR. Lower values indicate smaller errors.

```mermaid
flowchart LR
  A["Workbook or synthetic example"] --> B["Material price series"]
  B --> C["Volatility and monthly forecast"]
  B --> D["Rolling backtest"]
  C --> E["Optional market commentary"]
```

Both the issue and target months must have observed prices. The backtest scores up to six eligible targets.

![Compare one-month errors in the backtest.](docs/screenshots/material-3.png)

![Rotate the price-change chart to review the monthly series.](docs/screenshots/price-in-depth.jpg)

## Workflow overview

![Price analysis workflow](docs/workflow.svg)

1. Load monthly prices.
2. Select a material.
3. Compare projections.
4. Export the forecast.

## Quick check

1. Open the sample series.
2. Set a price-change threshold.
3. Switch on the last-price baseline.
4. Open Backtest.
5. Compare the mean absolute errors.
6. Download both projections as a CSV file.

**Expected result.** The CSV contains the trend projection and the last-price baseline. The backtest shows errors from earlier months.

**If the check fails.** If no observations appear, check the worksheet column names and date formats. Use numeric prices in INR.
