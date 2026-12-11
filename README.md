# India Air Quality Intelligence

An interactive data analytics project exploring PM2.5 pollution patterns across 10 major Indian cities using Python, Pandas, and Streamlit.

**[🚀 Live Dashboard](https://airqualityindex-azsk.streamlit.app)**

## Project Overview

This project analyses station-level PM2.5 measurements across 10 Indian cities during November 1–30, 2024. It explores differences in pollution levels, daily trends, variability, and potential outliers through exploratory data analysis and an interactive dashboard.

## Cities Analysed

Delhi, Kanpur, Mumbai, Bengaluru, Chennai, Kolkata, Hyderabad, Pune, Lucknow, and Jaipur.

## Key Findings

- Delhi recorded the highest average PM2.5 concentration among the cities analysed.
- Bengaluru recorded the lowest average PM2.5 concentration in the dataset.
- Daily pollution trends varied across cities, with some showing noticeable fluctuations.
- IQR-based analysis identified potential high-value outliers, with Delhi having the largest number.
- Pollution levels and reporting patterns varied across stations and cities.

## Dashboard Features

- City-wise average PM2.5 comparison.
- Interactive daily pollution trend visualisation.
- Potential outlier analysis using the Interquartile Range (IQR) method.
- Key analytical insights and summary statistics.
- Methodology and data limitations.
- Downloadable dataset and dataset preview.

## Tools & Technologies

- **Python** – Data processing and analysis
- **Pandas & NumPy** – Data manipulation and numerical analysis
- **Matplotlib / Plotly** – Data visualisation
- **Streamlit** – Interactive dashboard
- **Git & GitHub** – Version control and project hosting

## Data Source

Air quality measurements were obtained through the [XKDR Air Quality API](https://airquality.xkdr.org/).

## Methodology

1. Retrieved PM2.5 measurement data through the API.
2. Combined station-level observations across the selected cities.
3. Explored data distributions, summary statistics, and reporting patterns.
4. Compared average PM2.5 concentrations across cities.
5. Analysed daily trends and variability.
6. Identified potential outliers using the IQR method.
7. Developed and deployed an interactive Streamlit dashboard.

## Important Limitations

- The analysis covers only November 2024 and does not represent year-round pollution patterns.
- Measurements are station-level observations, not population-weighted citywide estimates.
- Differences in station coverage and reporting may influence city comparisons.
- Identified outliers may represent genuine pollution events and should not automatically be treated as errors.
- PM2.5 concentration is not the same as AQI.

## Repository Structure

```text
Air_Quality_Index/
│
├── dashboard/
│   └── app.py
│
├── data/
│   └── master_data.csv
│
├── images/
│   ├── dashboard_overview.png
│   ├── daily_trends.png
│   └── outlier_analysis.png
│
├── notebooks/
│   └── 01_data_exploration.ipynb
│
├── src/
│
├── README.md
└── requirements.txt
```

## Run Locally

Clone the repository:

```bash
git clone https://github.com/azsk294/Air_Quality_Index.git
cd Air_Quality_Index
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the dashboard:

```bash
streamlit run dashboard/app.py
```

---

**Project:** India Air Quality Intelligence  
**Dashboard:** https://airqualityindex-azsk.streamlit.app  
**Repository:** https://github.com/azsk294/Air_Quality_Index
