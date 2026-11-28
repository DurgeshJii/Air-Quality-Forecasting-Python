# 🌫️ Air Quality Analysis & Forecasting Dashboard

An interactive data analysis and forecasting visualization project built using Python, Pandas, Plotly, and Streamlit.

Explore air-quality time-series data, analyze Relative Humidity (RH), visualize forecast trends, compare actual and forecast values, and examine prediction uncertainty through an interactive dashboard.

## 🚀 Live Dashboard

**[Open Air Quality Forecast Dashboard](https://air-quality-forecasting-durgesh.streamlit.app/)**

## 📌 Project Overview

This project focuses on time-series analysis and Relative Humidity forecasting using environmental and air-quality data.

The project includes a Jupyter Notebook for analysis and forecast visualization, along with an interactive Streamlit dashboard for exploring the supplied forecast results.

The dashboard automatically fetches the default CSV dataset from GitHub. Users can also upload their own compatible CSV file.

## 🎯 Project Objectives

- Analyze air-quality time-series data.
- Explore Relative Humidity (RH) observations.
- Visualize forecast values over time.
- Compare actual RH with forecasted RH.
- Understand forecast uncertainty intervals.
- Calculate key statistical indicators.
- Build and deploy an interactive dashboard.

## 📂 Dataset Information

The original dataset contains 9,357 observations and 17 columns.

Important variables:

| Column | Description |
|---|---|
| `ds` | Date and time |
| `rh` | Actual Relative Humidity |
| `yhat` | Forecast value |
| `yhat_lower` | Lower forecast bound |
| `yhat_upper` | Upper forecast bound |
| `t` | Temperature |
| `ah` | Absolute Humidity |
| `CO(GT)` | Carbon Monoxide measurement |
| `NOx(GT)` | Nitrogen Oxides measurement |
| `NO2(GT)` | Nitrogen Dioxide measurement |

**Dashboard requirement:** The dashboard uses five columns: `ds`, `rh`, `yhat`, `yhat_lower`, and `yhat_upper`.

## ✨ Dashboard Features

- **Automatic Data Loading:** Fetches the default CSV directly from GitHub.
- **Custom CSV Upload:** Supports uploading another compatible dataset.
- **KPI Cards:** Displays average actual RH, average forecast, maximum upper bound, and minimum lower bound.
- **Forecast Trend:** Interactive time-series forecast visualization.
- **Uncertainty Interval:** Displays lower and upper forecast bounds.
- **Actual vs Forecast:** Compares observed RH with forecast values.
- **Date Range Filter:** Explore selected time periods.
- **Data Table:** View filtered dataset records.
- **CSV Download:** Download filtered data.

## 📊 Project Visualizations

### 1. Forecast Over Time

![Forecast Line Chart](forecast_line_chart.png)

### 2. Forecast Uncertainty Interval

![Forecast Uncertainty Chart](uncertainty_area_chart.png)

### 3. Actual RH vs Forecast

![Actual RH vs Forecast](rh_vs_yhat_comparison_chart.png)

### 4. Key Metrics

![Key Metrics Dashboard](key_metrics_cards.png)

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Streamlit
- Jupyter Notebook
- Git and GitHub

## ⚙️ Run the Project Locally

### 1. Clone the repository

```bash
git clone https://github.com/DurgeshJii/Air-Quality-Forecasting-Python.git
```

### 2. Open the project folder

```bash
cd Air-Quality-Forecasting-Python
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Streamlit dashboard

```bash
streamlit run app.py
```

The dashboard will open in your browser, usually at:

`http://localhost:8501`

## 📈 Forecast Evaluation

The existing project analysis reports the following evaluation results after excluding invalid RH placeholder values:

| Metric | Value |
|---|---:|
| Valid observations | 8,991 |
| MAE | 9.42 |
| RMSE | 12.14 |
| Correlation | 0.714 |
| Interval Coverage | 81.95% |
| Average Interval Width | 30.97 |

These are results reported by the project analysis, not metrics calculated dynamically by the Streamlit dashboard.

## ⚠️ Data Quality Note

The original dataset contains `-200` placeholder values representing missing or invalid sensor readings.

These values should not be interpreted as real measurements. Data cleaning is important before performing statistical analysis or evaluating forecast performance.

## 🔍 Important Project Note

The Streamlit dashboard visualizes forecast values and prediction intervals already supplied in the CSV dataset. It does not independently train or execute a forecasting model.

## 🔮 Future Improvements

- Train and integrate a forecasting model.
- Add dynamic prediction for new observations.
- Compare multiple forecasting algorithms.
- Add residual analysis and additional evaluation metrics.
- Explore seasonal patterns.
- Extend forecasting to pollutant measurements.

## 👨‍💻 Author

**Durgesh Yadav**

Aspiring Data Analyst / Data Scientist

Skills: Python | SQL | Power BI | Excel | Statistics | Machine Learning | Data Visualization

---

If you find this project useful, feel free to ⭐ star the repository!
