import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ==================================================
# Page Configuration
# ==================================================
st.set_page_config(
    page_title="Bike Sharing Dashboard",
    page_icon="🚲",
    layout="wide"
)

# ==================================================
# Load Dataset
# ==================================================
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "main_data.csv"

@st.cache_data
def load_data():
    df = pd.read_csv(DATA_PATH)
    df["dteday"] = pd.to_datetime(df["dteday"])
    return df

df = load_data()

# ==================================================
# Sidebar
# ==================================================
st.sidebar.title("🚲 Bike Sharing Dashboard")

selected_year = st.sidebar.selectbox(
    "Select Year",
    sorted(df["yr"].unique())
)

selected_season = st.sidebar.multiselect(
    "Select Season",
    sorted(df["season"].unique()),
    default=sorted(df["season"].unique())
)

selected_weather = st.sidebar.multiselect(
    "Select Weather",
    sorted(df["weathersit"].unique()),
    default=sorted(df["weathersit"].unique())
)

filtered_df = df[
    (df["yr"] == selected_year) &
    (df["season"].isin(selected_season)) &
    (df["weathersit"].isin(selected_weather))
]

# ==================================================
# Header
# ==================================================
st.title("🚲 Bike Sharing Dashboard")

st.markdown("""
Dashboard ini menyajikan hasil analisis **Bike Sharing Dataset**
berdasarkan tahun, musim, dan kondisi cuaca.
""")

st.divider()

# ==================================================
# KPI
# ==================================================
col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Rentals",
    f"{filtered_df['cnt'].sum():,.0f}"
)

col2.metric(
    "Average Rentals",
    f"{filtered_df['cnt'].mean():.1f}"
)

col3.metric(
    "Highest Rental",
    f"{filtered_df['cnt'].max():,.0f}"
)

col4.metric(
    "Lowest Rental",
    f"{filtered_df['cnt'].min():,.0f}"
)

st.divider()

# ==================================================
# Chart 1
# ==================================================
st.subheader("Average Bike Rentals by Hour")

hourly = filtered_df.groupby("hr")["cnt"].mean()

fig, ax = plt.subplots(figsize=(10,5))

ax.plot(hourly.index,
        hourly.values,
        marker="o",
        linewidth=2)

ax.set_xlabel("Hour")
ax.set_ylabel("Average Rentals")
ax.grid(alpha=.3)

st.pyplot(fig)

# ==================================================
# Chart 2
# ==================================================
st.subheader("Average Bike Rentals by Weather")

weather = (
    filtered_df
    .groupby("weathersit")["cnt"]
    .mean()
    .reset_index()
)

fig, ax = plt.subplots(figsize=(8,5))

sns.barplot(
    data=weather,
    x="weathersit",
    y="cnt",
    ax=ax
)

ax.set_xlabel("Weather")
ax.set_ylabel("Average Rentals")

st.pyplot(fig)

# ==================================================
# Chart 3
# ==================================================
st.subheader("Average Bike Rentals by Season")

season = (
    filtered_df
    .groupby("season")["cnt"]
    .mean()
    .reset_index()
)

fig, ax = plt.subplots(figsize=(8,5))

sns.barplot(
    data=season,
    x="season",
    y="cnt",
    ax=ax
)

ax.set_xlabel("Season")
ax.set_ylabel("Average Rentals")

st.pyplot(fig)

# ==================================================
# Chart 4
# ==================================================
st.subheader("Average Bike Rentals by Working Day")

working = (
    filtered_df
    .groupby("workingday")["cnt"]
    .mean()
    .reset_index()
)

fig, ax = plt.subplots(figsize=(7,5))

sns.barplot(
    data=working,
    x="workingday",
    y="cnt",
    ax=ax
)

ax.set_xlabel("")
ax.set_ylabel("Average Rentals")

st.pyplot(fig)

# ==================================================
# Advanced Analysis
# ==================================================
st.subheader("Rule-Based Clustering of Rental Demand")

hourly_avg = (
    filtered_df
    .groupby("hr")["cnt"]
    .mean()
    .reset_index()
)

q1 = hourly_avg["cnt"].quantile(.25)
q3 = hourly_avg["cnt"].quantile(.75)

def demand(x):
    if x < q1:
        return "Low Demand"
    elif x < q3:
        return "Medium Demand"
    else:
        return "High Demand"

hourly_avg["Demand Category"] = hourly_avg["cnt"].apply(demand)

fig, ax = plt.subplots(figsize=(10,5))

sns.barplot(
    data=hourly_avg,
    x="hr",
    y="cnt",
    hue="Demand Category",
    ax=ax
)

ax.set_xlabel("Hour")
ax.set_ylabel("Average Rentals")

st.pyplot(fig)

st.divider()

st.caption("Dicoding Data Analysis Submission | Bike Sharing Dataset")