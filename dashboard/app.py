import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="India Air Quality Intelligence",
    layout="wide"
)
# SIDEBAR DESIGN

st.sidebar.markdown("""
<div style="padding: 15px 5px 25px 5px;">

<p style="
    color: #78977E;
    font-size: 11px;
    letter-spacing: 2px;
    font-weight: bold;
">
    DATA INTELLIGENCE
</p>

<h2 style="
    color: #183D30;
    font-size: 23px;
    line-height: 1.3;
">
    Air Quality<br>Explorer
</h2>

<p style="color: #78877D; font-size: 13px;">
    India • November 2024
</p>

</div>
""", unsafe_allow_html=True)

st.sidebar.divider()

st.sidebar.markdown("### Project Information")

st.sidebar.markdown("""
**Parameter:** PM2.5

**Cities:** 10

**Duration:** 30 days

**Records:** 3,846
""")

st.sidebar.divider()

st.sidebar.markdown("### Data Source")

st.sidebar.markdown(
    "[XKDR Air Quality API](https://airquality.xkdr.org/)"
)

st.sidebar.caption(
    "Built with Python, Pandas, Plotly and Streamlit."
)
st.markdown("""
<style>


/* Improve chart axis title readability */
.js-plotly-plot .g-xtitle text,
.js-plotly-plot .g-ytitle text {
    fill: #183D30 !important;
    font-weight: 600 !important;
}

/* Improve chart tick labels */
.js-plotly-plot .xtick text,
.js-plotly-plot .ytick text {
    fill: #365344 !important;
}

/* Improve dropdown text */
div[data-baseweb="select"] span {
    color: #183D30 !important;
    font-weight: 600 !important;
}


/* Main background */
.stApp {
    background-color: #F6F7F2;
    color: #20372E;
}

/* Main content spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1400px;
}

/* Main headings */
h1 {
    color: #183D30 !important;
    font-size: 2.7rem !important;
    font-weight: 750 !important;
    letter-spacing: -1.5px;
}

h2, h3 {
    color: #244C3B !important;
    font-weight: 650 !important;
}

/* Paragraphs */
p {
    color: #64746A;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #E9EEE6;
    border-right: 1px solid #D9E2D6;
}

/* Metric cards */
div[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #E2E9DF;
    padding: 22px 20px;
    border-radius: 16px;
    box-shadow: 0 3px 12px rgba(31, 64, 47, 0.04);
}

div[data-testid="stMetricLabel"] {
    color: #758579;
}

div[data-testid="stMetricValue"] {
    color: #214B38;
    font-weight: 750;
}

/* Charts and tables */
div[data-testid="stDataFrame"] {
    border: 1px solid #E1E8DF;
    border-radius: 12px;
    overflow: hidden;
}

/* Dropdowns */
div[data-baseweb="select"] > div {
    background-color: white;
    border-radius: 10px;
    border-color: #DCE5DA;
}

/* Expanders */
details {
    background: #FFFFFF;
    border: 1px solid #E0E8DE;
    border-radius: 12px;
    padding: 8px;
}

/* Horizontal dividers */
hr {
    border-color: #DCE5DA;
}

/* Success messages */
div[data-testid="stAlert"] {
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<div style="padding: 12px 0 25px 0;">

<p style="
    color: #72917B;
    font-size: 12px;
    letter-spacing: 3px;
    font-weight: 700;
">
    ENVIRONMENTAL DATA • INDIA • 2024
</p>

<h1 style="
    font-size: 42px;
    color: #183D30;
    letter-spacing: -1.8px;
    margin-bottom: 5px;
">
    India Air Quality Intelligence
</h1>

<p style="
    font-size: 16px;
    color: #78877D;
">
    Understanding urban PM2.5 patterns across ten Indian cities.
</p>

</div>
""", unsafe_allow_html=True)

import os

data_path = os.path.join(
    os.path.dirname(__file__),
    "..",
    "data",
    "master_data.csv"
)

master_df = pd.read_csv(data_path)


st.markdown("## 01 — Project Overview")
st.markdown("## 02 — City-wise Comparison")
st.markdown("## 03 — Daily Pollution Trends")
st.markdown("## 04 — Outlier Analysis")
st.markdown("## 05 — Key Findings")

avg_pm25 = master_df['mean'].mean()
total_cities = master_df['city'].nunique()
total_days = master_df['period_start'].nunique()
total_records = len(master_df)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Average PM2.5", f"{avg_pm25:.2f} µg/m³")
col2.metric("Cities Covered", total_cities)
col3.metric("Study Period", f"{total_days} Days")
col4.metric("Total Records", f"{total_records:,}")


# ==========================================
# 01 — UNDERSTANDING PM2.5
# ==========================================

st.markdown("## 01 — Understanding PM2.5")

st.markdown("""
PM2.5 refers to fine particulate matter with a diameter
of 2.5 micrometres or less. These particles can penetrate
deep into the respiratory system and are associated with
adverse health effects.
""")

# Reference standards

st.markdown("### When is PM2.5 considered high?")

col1, col2 = st.columns(2)

with col1:
    st.markdown("#### India's NAAQS")
    st.metric("24-hour standard", "60 µg/m³")
    st.metric("Annual standard", "40 µg/m³")

with col2:
    st.markdown("#### WHO 2021 guidelines")
    st.metric("24-hour guideline", "15 µg/m³")
    st.metric("Annual guideline", "5 µg/m³")

st.caption(
    "Sources: CPCB National Ambient Air Quality Standards "
    "and WHO Global Air Quality Guidelines (2021)."
)

st.markdown("---")

# What higher concentration means

st.markdown("### What do these numbers tell us?")

st.markdown("""
- Higher PM2.5 concentration means more fine particulate
  matter in the measured air.
- Prolonged exposure to elevated PM2.5 is associated
  with respiratory and cardiovascular health risks.
- A lower concentration indicates comparatively less
  particulate pollution in the observations.
""")

st.info(
    "Important: The reference standards use specific "
    "24-hour and annual averaging periods. Our city-level "
    "figures are pooled station-day averages for November "
    "2024. They are useful for comparison but cannot "
    "establish regulatory compliance."
)

st.markdown("---")

# ==========================================
# 02 — CITY-WISE PM2.5 COMPARISON
# ==========================================

st.markdown("## 02 — City-wise PM2.5 Comparison")

city_avg = (
    master_df.groupby('city')['mean']
    .mean()
    .sort_values(ascending=False)
)

city_chart_df = (
    city_avg.rename("avg_pm25")
    .reset_index()
)

fig = px.bar(
    city_chart_df,
    x="avg_pm25",
    y="city",
    orientation="h",
    text_auto=".1f",
    color="avg_pm25",
    color_continuous_scale=["#C8DCCB", "#315D45"]
)

fig.update_layout(
    paper_bgcolor="#FFFFFF",
    plot_bgcolor="#FFFFFF",
    font=dict(
        family="Arial",
        color="#183D30",
        size=13
    ),
    xaxis_title="Average PM2.5 (µg/m³)",
    yaxis_title="",
    coloraxis_showscale=False,
    margin=dict(l=15, r=25, t=25, b=20),
    height=450
)

fig.update_yaxes(
    categoryorder="total ascending",
    showgrid=False,
    tickfont=dict(
        family="Arial",
        size=15,
        color="#183D30"
    )
)

fig.update_xaxes(
    gridcolor="#E8EEE6",
    zeroline=False,
    tickfont=dict(
        color="#365344",
        size=13
    )
)

fig.update_traces(
    textfont=dict(
        color="#183D30",
        size=14
    )
)

st.plotly_chart(fig, use_container_width=True)



# ==========================================
# 03 — DAILY PM2.5 TRENDS
# ==========================================

st.markdown("## 03 — Daily PM2.5 Trends")

city_list = sorted(master_df['city'].unique())

selected_city = st.selectbox(
    "Select a city",
    city_list
)

city_daily = (
    master_df[master_df['city'] == selected_city]
    .groupby('period_start')['mean']
    .mean()
)

trend_df = (
    city_daily.rename("pm25")
    .reset_index()
)

fig = px.line(
    trend_df,
    x="period_start",
    y="pm25",
    markers=True
)

fig.update_traces(
    line=dict(color="#315D45", width=3),
    marker=dict(color="#789B7C", size=7)
)

fig.update_layout(
    paper_bgcolor="#FFFFFF",
    plot_bgcolor="#FFFFFF",
    font=dict(
        family="Arial",
        color="#183D30",
        size=13
    ),
    xaxis_title="Date",
    yaxis_title="PM2.5 (µg/m³)",
    margin=dict(l=20, r=20, t=25, b=20),
    height=420
)

fig.update_xaxes(
    showgrid=False,
    tickfont=dict(
        color="#365344",
        size=13
    )
)

fig.update_yaxes(
    gridcolor="#E8EEE6",
    tickfont=dict(
        color="#183D30",
        size=13
    )
)

st.plotly_chart(fig, use_container_width=True)

st.subheader("Potential Outlier Analysis")


# ==========================================
# 04 — POTENTIAL OUTLIER ANALYSIS
# ==========================================

st.markdown("## 04 — Potential Outlier Analysis")

st.markdown(
    "<p style='color:#78877D;'>"
    "City-wise distribution of statistically identified "
    "upper-end PM2.5 outliers."
    "</p>",
    unsafe_allow_html=True
)

# Calculate Q1 and Q3 for each city
q1 = master_df.groupby('city')['mean'].transform(
    'quantile', 0.25
)

q3 = master_df.groupby('city')['mean'].transform(
    'quantile', 0.75
)

# Calculate IQR and upper bound
iqr = q3 - q1
upper_bound = q3 + 1.5 * iqr

# Identify potential outliers
outliers = master_df[master_df['mean'] > upper_bound]

# Calculate outlier counts for all cities
city_list = sorted(master_df['city'].unique())

outlier_counts = (
    outliers['city']
    .value_counts()
    .reindex(city_list, fill_value=0)
)

# Calculate total readings per city
total_readings = (
    master_df['city']
    .value_counts()
    .reindex(city_list)
)

# Calculate outlier percentages
outlier_percentage = (
    outlier_counts / total_readings * 100
).round(2)

# Create chart data
outlier_chart_df = (
    outlier_percentage
    .rename("outlier_percentage")
    .reset_index()
)

outlier_chart_df.columns = [
    "city", "outlier_percentage"
]

# Create styled chart
fig = px.bar(
    outlier_chart_df.sort_values("outlier_percentage"),
    x="outlier_percentage",
    y="city",
    orientation="h",
    text_auto=".2f",
    color="outlier_percentage",
    color_continuous_scale=[
        "#D5E5D5", "#315D45"
    ]
)

fig.update_layout(
    paper_bgcolor="#FFFFFF",
    plot_bgcolor="#FFFFFF",
    font=dict(
        family="Arial",
        color="#183D30"
    ),
    xaxis_title="Potential Outliers (%)",
    yaxis_title="",
    coloraxis_showscale=False,
    height=430,
    margin=dict(l=15, r=20, t=20, b=20)
)

fig.update_yaxes(
    categoryorder="total ascending",
    tickfont=dict(
        family="Arial",
        size=14,
        color="#183D30"
    ),
    showgrid=False
)

fig.update_xaxes(
    gridcolor="#E8EEE6",
    tickfont=dict(
        color="#365344",
        size=12
    )
)

fig.update_traces(
    textfont=dict(
        color="#183D30",
        size=13
    )
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# Create outlier summary table
outlier_summary = pd.DataFrame({
    "Potential Outliers": outlier_counts,
    "Outlier Percentage (%)": outlier_percentage
})

# Apply aesthetic styling to table
styled_summary = (
    outlier_summary.style
    .format({
        "Outlier Percentage (%)": "{:.2f}%"
    })
    .set_properties(**{
        "color": "#365344",
        "background-color": "#FFFFFF",
        "font-size": "14px"
    })
    .set_table_styles([
        {
            "selector": "th",
            "props": [
                ("color", "#183D30"),
                ("background-color", "#E9EEE6"),
                ("font-weight", "bold"),
                ("font-size", "14px")
            ]
        }
    ])
)

st.markdown("### Outlier Summary")

st.dataframe(
    styled_summary,
    use_container_width=True,
    height=390
)

st.caption(
    "Note: Statistical outliers are not necessarily "
    "measurement errors. They may represent genuine "
    "pollution spikes."
)


st.subheader("Key Analytical Insights")

# Find city with highest and lowest average PM2.5
highest_city = city_avg.idxmax()
lowest_city = city_avg.idxmin()

highest_value = city_avg.max()
lowest_value = city_avg.min()

# Find the city with the most variable daily averages
daily_city_avg = master_df.pivot_table(
    index='period_start',
    columns='city',
    values='mean',
    aggfunc='mean'
)

variability = daily_city_avg.std()
most_variable = variability.idxmax()
least_variable = variability.idxmin()

# Display insights
st.markdown(f"""
**1. Highest average PM2.5:**  
{highest_city} recorded the highest average concentration
at {highest_value:.2f} µg/m³.

**2. Lowest average PM2.5:**  
{lowest_city} recorded the lowest average concentration
at {lowest_value:.2f} µg/m³.

**3. Daily variability:**  
{most_variable} had the highest standard deviation in daily
average PM2.5, while {least_variable} had the lowest.
""")

st.markdown("### 4. Lowest observed PM2.5 concentration:")

st.markdown("""
**Bengaluru** recorded the lowest average PM2.5
concentration among the 10 cities analysed, at
39.27 µg/m³.

This indicates comparatively lower fine particulate
pollution in the observations collected during
November 2024.

However, this does not establish Bengaluru as
the safest city overall, since the analysis covers
only PM2.5 and a single month.
""")

st.divider()

st.divider()

st.markdown("## Download Dataset")

st.write(
    "Download the complete PM2.5 dataset used in this analysis."
)

csv = master_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Dataset (CSV)",
    data=csv,
    file_name="india_air_quality_november_2024.csv",
    mime="text/csv"
)


# ==========================================
# 06 — RAW DATASET PREVIEW
# ==========================================

st.markdown("## 06 — Explore the Dataset")

st.markdown(
    "<p style='color:#78877D;'>"
    "Explore a preview of the original station-level "
    "PM2.5 observations used in this analysis."
    "</p>",
    unsafe_allow_html=True
)

with st.expander("View sample records from the dataset"):

    st.caption(
        "Actual dataset preview — first 5 records "
        "from 3,846 station-day observations."
    )

    st.dataframe(
        master_df.head(),
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "The complete dataset is available through "
        "the Download Dataset button below."
    )

with st.expander("About this project and methodology"):

    st.markdown("""
    ### Project Overview

    This project analyses PM2.5 concentrations across
    10 Indian cities during November 2024.

    ### Methodology
    - Data collected through the XKDR Air Quality API.
    - Station-level daily measurements were analysed.
    - City averages were calculated using Pandas.
    - Daily trends and variability were examined.
    - Potential outliers were identified using the IQR method.

    ### Limitations
    - Data covers only one month.
    - Station averages are not population-weighted.
    - Station coverage varies between cities.
    - Potential outliers are not necessarily measurement errors.

    ### Important distinction
    PM2.5 concentration is not the same as AQI.
    """)


# ==========================================
# PROJECT FOOTER
# ==========================================

st.divider()

st.markdown("""
<div style="
    text-align: center;
    padding: 25px 10px;
    color: #78877D;
">

<h3 style="
    color: #183D30;
    letter-spacing: 1px;
">
    INDIA AIR QUALITY INTELLIGENCE
</h3>

<p style="font-size: 13px;">
    An independent data analytics project exploring
    PM2.5 patterns across 10 Indian cities.
</p>

<p style="font-size: 12px;">
    Data source:
    <a href="https://airquality.xkdr.org/"
       style="color: #315D45;">
       XKDR Air Quality API
    </a>
</p>

<p style="font-size: 11px;">
    Study period: November 2024 |
    Built with Python, Pandas, Plotly & Streamlit
</p>

<p style="font-size: 11px;">
    PM2.5 concentration is not equivalent to AQI.
    Results represent available station-level observations.
</p>

</div>
""", unsafe_allow_html=True)
