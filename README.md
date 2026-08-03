# Netflix Data Analysis & Business Intelligence Dashboard

An end-to-end data analytics project that explores Netflix's content catalog using **Python** and **Microsoft Power BI**. This project demonstrates data cleaning, exploratory data analysis (EDA), business intelligence reporting, and interactive dashboard development.

---

## Project Overview

This project was completed as part of the **Data Analysis Using Python Internship Program** at **Auspify Technologies**.

The analysis covers **8,786 Netflix titles** released between **1925 and 2021**, transforming raw data into meaningful business insights through Python-based analytics and an interactive Power BI dashboard.

### Objectives

- Clean and preprocess the Netflix dataset.
- Analyze the distribution of Movies and TV Shows.
- Identify top content-producing countries.
- Analyze content trends over time.
- Explore audience segmentation using ratings and genres.
- Develop an interactive Power BI dashboard.
- Generate business recommendations based on data analysis.

---

# Project Structure

```text
netflix_project/
│
├── dashboards/
│   ├── netflixdashboard.pbix
│   └── netflixdashboard.pdf
│
├── data/
│   ├── raw/
│   │   └── netflix_raw.csv
│   └── cleaned/
│       └── netflix_cleaned.csv
│
├── notebooks/
│
├── reports/
│   ├── business_dashboard.png
│   ├── business_insights_report.md
│   ├── FINAL_REPORT.md
│   ├── Task 2 - Content Type/
│   ├── Task 3 - Country Analysis/
│   ├── Task 4 - Release Year Trends/
│   └── Task 5 - Rating & Genre/
│
├── scripts/
│   ├── data_cleaning.py
│   ├── content_type_analysis.py
│   ├── country_analysis.py
│   ├── release_year_analysis.py
│   ├── rating_genre_analysis.py
│   └── business_insights_report.py
│
├── README.md
└── requirements.txt
```

---

# Technologies Used

| Category | Technologies |
|----------|--------------|
| Programming Language | Python |
| Data Processing | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn |
| Business Intelligence | Microsoft Power BI |
| Development Tools | VS Code, Jupyter Notebook |
| Version Control | Git, GitHub |

---

# Internship Tasks Completed

| Task | Description | Status |
|------|-------------|--------|
| Task 1 | Netflix Data Cleaning & Preparation | Completed |
| Task 2 | Content Type Analysis Dashboard | Completed |
| Task 3 | Country-Wise Netflix Content Analysis | Completed |
| Task 4 | Trend Analysis by Release Year | Completed |
| Task 5 | Content Rating & Genre Analysis | Completed |
| Task 6 | Netflix Business Insights Report | Completed |

---

# Installation and Setup

## Clone the Repository

```bash
git clone https://github.com/your-username/netflix-data-analysis.git
cd netflix-data-analysis
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

If the requirements file is unavailable, install the required packages manually.

```bash
pip install pandas numpy matplotlib seaborn openpyxl
```

---

# Running the Project

Run the scripts in the following order:

```bash
python scripts/data_cleaning.py
python scripts/content_type_analysis.py
python scripts/country_analysis.py
python scripts/release_year_analysis.py
python scripts/rating_genre_analysis.py
python scripts/business_insights_report.py
```

To explore the interactive dashboard, open:

```
dashboards/netflixdashboard.pbix
```

and connect it to:

```
data/cleaned/netflix_cleaned.csv
```

---

# Dashboard Features

### KPI Cards

- Total Titles
- Movies Count
- TV Shows Count
- Peak Release Year
- Top Rating
- Top Country

### Visualizations

- Movies vs TV Shows Distribution
- Rating Distribution
- Audience Segmentation
- Country-Wise Content Distribution
- Release Year Trend
- Genre Distribution

### Interactive Filters

- Type
- Rating
- Release Year
- Country

---

# Key Findings

| Metric | Observation |
|---------|-------------|
| Total Titles | 8,786 |
| Movies | Approximately 70% of the catalog |
| TV Shows | Approximately 30% of the catalog |
| Top Country | United States |
| Peak Release Year | 2018 |
| Most Common Rating | TV-MA |
| Most Common Genre | International Movies |

---

# Business Insights

- Netflix's catalog is dominated by Movies, although TV Shows continue to grow.
- The United States contributes the largest share of available content.
- Content production increased rapidly after 2015 and peaked around 2018.
- Adult-oriented content forms the largest audience segment.
- International content has become a major component of Netflix's strategy.

---

# Business Recommendations

- Increase investment in high-quality TV Shows to improve subscriber retention.
- Expand family-friendly content offerings.
- Continue investing in international productions.
- Diversify content across underrepresented genres.
- Monitor future release trends to optimize content planning.

---

# Reports Generated

- Data Cleaning Report
- Content Type Analysis
- Country Analysis
- Release Year Trend Analysis
- Rating & Genre Analysis
- Business Intelligence Report
- Power BI Dashboard

---

# Skills Demonstrated

### Data Analysis

- Data Cleaning
- Data Preprocessing
- Exploratory Data Analysis
- Data Transformation

### Data Visualization

- Matplotlib
- Seaborn
- Power BI

### Business Intelligence

- KPI Development
- Dashboard Design
- Data Storytelling
- Executive Reporting

### Technical Skills

- Python
- Pandas
- NumPy
- SQL Concepts
- Microsoft Power BI
- Git and GitHub

---

# Dashboard Preview

Add screenshots of the Power BI dashboard here.

Example:

```
reports/business_dashboard.png
```

---

# Documentation

| File | Description |
|------|-------------|
| README.md | Project overview and setup guide |
| FINAL_REPORT.md | Complete project report |
| requirements.txt | Python dependencies |

---

# Future Enhancements

- Build an interactive Streamlit dashboard.
- Deploy the project using Power BI Service.
- Automate report generation.
- Integrate additional streaming platform datasets for comparative analysis.

---

# Author

**Neha Kanaki**

B.Tech Computer Science Engineering

Data Analysis Using Python Intern

Auspify Technologies

---

# Acknowledgements

- Auspify Technologies
- Netflix Titles Dataset 
- Microsoft Power BI
- Python Open Source Community

---

# License

This project is licensed under the MIT License.

---

If you found this project useful, consider starring the repository.
