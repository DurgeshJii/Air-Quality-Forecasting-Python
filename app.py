
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Air Quality Forecast Dashboard",
    page_icon="🌫️",
    layout="wide",
)

st.title("🌫️ Air Quality Analysis & Forecast Dashboard")
st.caption(
    "Explore actual observations, forecast values, "
    "and prediction intervals."
)

# --------------------------------------------------
# DATA CONFIGURATION
# --------------------------------------------------

DATA_URL = (
    "https://raw.githubusercontent.com/DurgeshJii/"
    "Air-Quality-Forecasting-Python/main/Air_Quality_Data.csv"
)

REQUIRED_COLUMNS = [
    "ds",
    "rh",
    "yhat",
    "yhat_lower",
    "yhat_upper",
]

# --------------------------------------------------
# LOAD AND VALIDATE DATA
# --------------------------------------------------

@st.cache_data
def load_data(source):
    data = pd.read_csv(source)

    missing = [
        col for col in REQUIRED_COLUMNS
        if col not in data.columns
    ]

    if missing:
        raise ValueError(
            "Missing required column(s): "
            + ", ".join(missing)
        )

    data["ds"] = pd.to_datetime(
        data["ds"], errors="coerce"
    )

    for col in REQUIRED_COLUMNS[1:]:
        data[col] = pd.to_numeric(
            data[col], errors="coerce"
        )

    data = (
        data.dropna(subset=REQUIRED_COLUMNS)
        .sort_values("ds")
        .reset_index(drop=True)
    )

    if data.empty:
        raise ValueError(
            "No valid records found in the CSV."
        )

    return data


# --------------------------------------------------
# SIDEBAR - DATA SOURCE
# --------------------------------------------------

with st.sidebar:
    st.header("📁 Data")

    uploaded_file = st.file_uploader(
        "Upload another CSV (optional)",
        type=["csv"],
        help="Upload a CSV with the required forecast columns.",
    )

    st.info(
        "Required columns: ds, rh, yhat, "
        "yhat_lower and yhat_upper."
    )

# --------------------------------------------------
# AUTOMATIC GITHUB DATA LOADING
# --------------------------------------------------

try:
    if uploaded_file is not None:
        df = load_data(uploaded_file)
        st.success(
            "Custom dataset uploaded successfully!"
        )
    else:
        df = load_data(DATA_URL)
        st.success(
            "Dataset loaded automatically from GitHub!"
        )

except Exception as exc:
    st.error(f"Could not load the dataset: {exc}")
    st.stop()

st.success(f"Loaded {len(df):,} valid records.")

# --------------------------------------------------
# DATE FILTER
# --------------------------------------------------

start_date = df["ds"].min().date()
end_date = df["ds"].max().date()

with st.sidebar:
    st.divider()
    st.header("📅 Filters")

    date_range = st.date_input(
        "Select date range",
        value=(start_date, end_date),
        min_value=start_date,
        max_value=end_date,
    )

if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
    start, end = date_range

    view = df[
        (df["ds"].dt.date >= start)
        & (df["ds"].dt.date <= end)
    ].copy()
else:
    view = df.copy()

if view.empty:
    st.warning(
        "No records found for the selected date range."
    )
    st.stop()

# --------------------------------------------------
# KEY PERFORMANCE INDICATORS
# --------------------------------------------------

st.subheader("📊 Key Performance Indicators")

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Average Actual RH",
    f"{view['rh'].mean():.2f}"
)

c2.metric(
    "Average Forecast",
    f"{view['yhat'].mean():.2f}"
)

c3.metric(
    "Maximum Upper Bound",
    f"{view['yhat_upper'].max():.2f}"
)

c4.metric(
    "Minimum Lower Bound",
    f"{view['yhat_lower'].min():.2f}"
)

st.divider()

# --------------------------------------------------
# FORECAST OVER TIME
# --------------------------------------------------

st.subheader("📈 Forecast Over Time")

fig_forecast = px.line(
    view,
    x="ds",
    y="yhat",
    markers=True,
    labels={
        "ds": "Date and Time",
        "yhat": "Forecast Value",
    },
    title="Air Quality Forecast Trend",
)

fig_forecast.update_layout(
    hovermode="x unified",
    template="plotly_white",
)

st.plotly_chart(
    fig_forecast,
    use_container_width=True,
)

# --------------------------------------------------
# FORECAST UNCERTAINTY INTERVAL
# --------------------------------------------------

st.subheader("📉 Forecast Uncertainty Interval")

fig_band = go.Figure()

fig_band.add_trace(
    go.Scatter(
        x=view["ds"],
        y=view["yhat_upper"],
        mode="lines",
        line=dict(width=0),
        name="Upper Bound",
        showlegend=False,
    )
)

fig_band.add_trace(
    go.Scatter(
        x=view["ds"],
        y=view["yhat_lower"],
        mode="lines",
        line=dict(width=0),
        fill="tonexty",
        fillcolor="rgba(0, 100, 200, 0.18)",
        name="Prediction Interval",
    )
)

fig_band.add_trace(
    go.Scatter(
        x=view["ds"],
        y=view["yhat"],
        mode="lines",
        name="Forecast (yhat)",
    )
)

fig_band.update_layout(
    xaxis_title="Date and Time",
    yaxis_title="Forecast Value",
    hovermode="x unified",
    template="plotly_white",
)

st.plotly_chart(
    fig_band,
    use_container_width=True,
)

# --------------------------------------------------
# ACTUAL RH VS FORECAST
# --------------------------------------------------

st.subheader("📊 Actual RH vs Forecast")

fig_compare = go.Figure()

fig_compare.add_trace(
    go.Scatter(
        x=view["ds"],
        y=view["rh"],
        mode="lines",
        name="Actual RH",
    )
)

fig_compare.add_trace(
    go.Scatter(
        x=view["ds"],
        y=view["yhat"],
        mode="lines",
        name="Forecast RH",
    )
)

fig_compare.update_layout(
    xaxis_title="Date and Time",
    yaxis_title="Relative Humidity (RH)",
    hovermode="x unified",
    template="plotly_white",
)

st.plotly_chart(
    fig_compare,
    use_container_width=True,
)

# --------------------------------------------------
# DATA TABLE
# --------------------------------------------------

with st.expander("📋 View Dataset"):
    st.dataframe(
        view,
        use_container_width=True,
    )

# --------------------------------------------------
# DOWNLOAD FILTERED DATA
# --------------------------------------------------

csv = view.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇️ Download Filtered Data as CSV",
    data=csv,
    file_name="air_quality_filtered_data.csv",
    mime="text/csv",
)

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "Note: This dashboard displays forecast values "
    "supplied in the CSV. It does not train or run "
    "a forecasting model."
)

st.caption(
    "Developed using Python, Streamlit, Pandas and Plotly."
)
