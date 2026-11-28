import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="Air Quality Forecast Dashboard",
    page_icon="🌫️",
    layout="wide",
)

st.title("🌫️ Air Quality Analysis & Forecast Dashboard")
st.caption("Explore actual observations, forecast values, and prediction intervals.")

REQUIRED_COLUMNS = ["ds", "rh", "yhat", "yhat_lower", "yhat_upper"]

@st.cache_data
def load_data(file):
    data = pd.read_csv(file)
    missing = [col for col in REQUIRED_COLUMNS if col not in data.columns]
    if missing:
        raise ValueError("Missing required column(s): " + ", ".join(missing))
    data["ds"] = pd.to_datetime(data["ds"], errors="coerce")
    for col in REQUIRED_COLUMNS[1:]:
        data[col] = pd.to_numeric(data[col], errors="coerce")
    data = data.dropna(subset=REQUIRED_COLUMNS).sort_values("ds")
    if data.empty:
        raise ValueError("No valid rows remain after parsing the required columns.")
    return data



DATA_URL = "https://raw.githubusercontent.com/DurgeshJii/Air-Quality-Forecasting-Python/main/Air_Quality_Data.csv"

with st.sidebar:
    st.header("Data")
    uploaded_file = st.file_uploader(
        "Upload another CSV (optional)",
        type=["csv"],
    )

    st.info(
        "Required columns: ds (date/time), rh (actual relative humidity), "
        "yhat (forecast), yhat_lower and yhat_upper (forecast interval)."
    )

try:
    if uploaded_file is not None:
        df = load_data(uploaded_file)
        st.success("Custom dataset uploaded successfully!")
    else:
        df = load_data(DATA_URL)
        st.success("Dataset loaded automatically from GitHub!")

except Exception as exc:
    st.error(f"Could not load the dataset: {exc}")
    st.stop()


try:
    df = load_data(uploaded_file)
except Exception as exc:
    st.error(f"Could not load the CSV: {exc}")
    st.stop()

st.success(f"Loaded {len(df):,} valid records.")
start_date = df["ds"].min().date()
end_date = df["ds"].max().date()

with st.sidebar:
    st.header("Filters")
    date_range = st.date_input(
        "Select date range",
        value=(start_date, end_date),
        min_value=start_date,
        max_value=end_date,
    )

if isinstance(date_range, tuple) and len(date_range) == 2:
    start, end = date_range
    view = df[(df["ds"].dt.date >= start) & (df["ds"].dt.date <= end)].copy()
else:
    view = df.copy()

if view.empty:
    st.warning("No records found for the selected date range.")
    st.stop()

c1, c2, c3, c4 = st.columns(4)
c1.metric("Average actual RH", f"{view['rh'].mean():.2f}")
c2.metric("Average forecast", f"{view['yhat'].mean():.2f}")
c3.metric("Maximum upper bound", f"{view['yhat_upper'].max():.2f}")
c4.metric("Minimum lower bound", f"{view['yhat_lower'].min():.2f}")

st.divider()

st.subheader("Forecast over time")
fig_forecast = px.line(
    view, x="ds", y="yhat", markers=True,
    labels={"ds": "Date and time", "yhat": "Forecast value"},
)
fig_forecast.update_layout(hovermode="x unified")
st.plotly_chart(fig_forecast, use_container_width=True)

st.subheader("Forecast uncertainty interval")
fig_band = go.Figure()
fig_band.add_trace(go.Scatter(
    x=view["ds"], y=view["yhat_upper"], mode="lines",
    line=dict(width=0), name="Upper bound", showlegend=False
))
fig_band.add_trace(go.Scatter(
    x=view["ds"], y=view["yhat_lower"], mode="lines",
    line=dict(width=0), fill="tonexty",
    fillcolor="rgba(0, 100, 200, 0.18)", name="Prediction interval"
))
fig_band.add_trace(go.Scatter(
    x=view["ds"], y=view["yhat"], mode="lines",
    name="Forecast (yhat)"
))
fig_band.update_layout(
    xaxis_title="Date and time", yaxis_title="Forecast value",
    hovermode="x unified", template="plotly_white"
)
st.plotly_chart(fig_band, use_container_width=True)

st.subheader("Actual RH vs forecast")
fig_compare = go.Figure()
fig_compare.add_trace(go.Scatter(
    x=view["ds"], y=view["rh"], mode="lines+markers", name="Actual RH"
))
fig_compare.add_trace(go.Scatter(
    x=view["ds"], y=view["yhat"], mode="lines+markers", name="Forecast RH"
))
fig_compare.update_layout(
    xaxis_title="Date and time", yaxis_title="Relative humidity (RH)",
    hovermode="x unified", template="plotly_white"
)
st.plotly_chart(fig_compare, use_container_width=True)

with st.expander("View data table"):
    st.dataframe(view, use_container_width=True)

csv = view.to_csv(index=False).encode("utf-8")
st.download_button(
    "Download filtered data as CSV",
    data=csv,
    file_name="air_quality_filtered_data.csv",
    mime="text/csv",
)
st.caption("Note: This dashboard displays forecast values supplied in the uploaded CSV. It does not train or run a forecasting model.")
