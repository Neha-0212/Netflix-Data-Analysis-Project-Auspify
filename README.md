```markdown
# Netflix Data Analysis Project  
## A Complete Business Intelligence Solution for Content Strategy  

**Prepared for:** Auspify Technologies Internship Program  
**Date:** August 2026  
**Tools:** Python (Pandas, Matplotlib, Seaborn) | Microsoft Power BI  
**Dataset:** 8,786 Netflix Titles (1925–2021)  

---

## Project Overview

This project delivers a comprehensive business intelligence analysis of Netflix's content catalog as part of the **Data Analysis Using Python Internship Program** at Auspify Technologies.

We processed **8,786 titles** spanning 96 years (1925–2021) to uncover strategic insights about:

- Content mix (Movies vs. TV Shows)
- Geographic production patterns
- Historical release trends
- Audience targeting (ratings & genres)
- Actionable recommendations for content investment

The analysis follows a full end-to-end data pipeline from raw data cleaning to interactive dashboards and executive reporting.

---

## Internship Tasks Completed

| Task | Level | Status | Description |
|------|-------|--------|-------------|
| Task 1 | Easy | Complete | Netflix Data Cleaning & Preparation |
| Task 2 | Easy | Complete | Content Type Analysis Dashboard |
| Task 3 | Medium | Complete | Country-Wise Netflix Content Analysis |
| Task 4 | Medium | Complete | Trend Analysis by Release Year |
| Task 5 | Advanced | Complete | Content Rating & Genre Analysis |
| Task 6 | Advanced | Complete | Netflix Business Insights Report |

**All 6 tasks completed successfully.**

---

## Project Structure

```
netflix_project/
│
├── dashboards/
│   ├── netflixdahsboard.pbit          # Power BI template file
│   └── netflixdahsboard.pdf           # Dashboard export (PDF)
│
├── data/
│   ├── cleaned/
│   │   └── netflix_cleaned.csv        # Cleaned dataset (8,786 rows x 12 cols)
│   └── raw/
│       └── netflix_raw.csv            # Original raw data (8,790 rows)
│
├── notebooks/                          # (Optional) Jupyter notebooks
│
├── reports/                            # All visualizations & insight reports
│   ├── business_dashboard.png          # Consolidated 6-panel dashboard
│   ├── business_insights_report.md     # Executive summary (Markdown)
│   ├── business_insights_report.txt    # Executive summary (plain text)
│   │
│   ├── Task 2 - Content Type
│   │   ├── content_type_bar_chart.png
│   │   ├── content_type_count_plot.png
│   │   ├── content_type_pie_chart.png
│   │   └── task2_content_type_insights.md
│   │
│   ├── Task 3 - Country Analysis
│   │   ├── country_distribution_concentration.png
│   │   ├── country_top10_bar_chart.png
│   │   └── task3_country_insights.md
│   │
│   ├── Task 4 - Release Year Trends
│   │   ├── release_year_bar_chart_modern.png
│   │   ├── release_year_line_chart.png
│   │   └── release_year_summary.txt
│   │
│   ├── Task 5 - Rating & Genre
│   │   ├── genre_top15_barh.png
│   │   ├── rating_by_decade_heatmap.png
│   │   ├── rating_by_type_stacked.png
│   │   ├── rating_category_pie.png
│   │   ├── rating_top15_bar.png
│   │   └── task5_rating_genre_insights.md
│   │
│   └── FINAL_REPORT.md                 # Complete project report
│
├── scripts/
│   ├── business_insights_report.py     # Task 6 – Final consolidation
│   ├── content_type_analysis.py        # Task 2 – Content type distribution
│   ├── country_analysis.py             # Task 3 – Country-wise analysis
│   ├── data_cleaning.py                # Task 1 – Data preparation
│   ├── rating_genre_analysis.py        # Task 5 – Rating & genre analysis
│   └── release_year_analysis.py        # Task 4 – Release year trends
│
├── README.md                           # This file
└── requirements.txt                    # Python dependencies
```

---

## Technologies Used

| Category | Tools |
|----------|-------|
| Data Processing | Python, Pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| Business Intelligence | Microsoft Power BI |
| Development | VS Code, Jupyter |
| Version Control | Git, GitHub |
| Documentation | Markdown, PDF |

---

## Installation & Setup

### Prerequisites
- Python 3.8+
- Power BI Desktop (for dashboard)
- Git (optional)

### Step 1: Clone the Repository

```bash
git clone https://github.com/your-username/netflix-data-analysis.git
cd netflix-data-analysis
```

### Step 2: Install Python Dependencies

```bash
pip install -r requirements.txt
```

If `requirements.txt` is not provided, install manually:

```bash
pip install pandas numpy matplotlib seaborn openpyxl
```

### Step 3: Run Data Cleaning (Task 1)

```bash
python scripts/data_cleaning.py
```

**Output:** `data/cleaned/netflix_cleaned.csv` (8,786 rows x 12 columns)

### Step 4: Run All Analysis Scripts

```bash
python scripts/content_type_analysis.py
python scripts/country_analysis.py
python scripts/release_year_analysis.py
python scripts/rating_genre_analysis.py
python scripts/business_insights_report.py
```

### Step 5: Open Power BI Dashboard

1. Launch Power BI Desktop.
2. Open `dashboards/netflixdahsboard.pbit`.
3. When prompted, connect to `data/cleaned/netflix_cleaned.csv`.
4. Explore the interactive dashboard.

---

## Key Findings

| Metric | Value | Insight |
|--------|-------|---------|
| Total Titles | 8,786 | Massive, diverse catalog |
| Movies vs TV Shows | 69.7% / 30.3% | Movie-heavy strategy |
| Peak Release Year | 2018 (1,144 titles) | Growth peaked pre-COVID |
| Top Producing Country | United States (3,240 titles) | US-centric catalog |
| Most Common Rating | TV-MA (3,204 titles) | Adult-focused content |
| Most Common Genre | International Movies (2,751 titles) | Global content strategy |
| Adult Content Share | 46.5% | Mature audience focus |
| Family Content Share | 13.6% | Underserved segment |

---

## Task Breakdown & Key Outputs

### Task 1 – Data Cleaning & Preparation (Easy)

**Description:** Prepare and organize the Netflix dataset for business analytics and reporting.

| Step | Action | Result |
|------|--------|--------|
| 1 | Import raw data | 8,790 rows x 10 columns |
| 2 | Handle missing values | Replaced 2,588 'Not Given' in Director, 287 in Country |
| 3 | Remove duplicates | Removed 4 duplicate records |
| 4 | Standardize columns | Converted Type, Country, Rating to categorical |
| 5 | Export cleaned data | 8,786 rows x 12 columns |

**Output:** `data/cleaned/netflix_cleaned.csv`  
**Script:** `scripts/data_cleaning.py`

---

### Task 2 – Content Type Analysis Dashboard (Easy)

**Description:** Analyze the distribution of Movies and TV Shows available on Netflix.

| Metric | Value |
|--------|-------|
| Movies | 6,123 (69.69%) |
| TV Shows | 2,663 (30.31%) |
| Ratio | 2.3:1 (Movies:TV Shows) |

**Key Insight:** Movies dominate the catalog, but TV Shows drive engagement and retention.

**Outputs:**
- `reports/content_type_bar_chart.png`
- `reports/content_type_pie_chart.png`
- `reports/content_type_count_plot.png`
- `reports/task2_content_type_insights.md`

**Script:** `scripts/content_type_analysis.py`

---

### Task 3 – Country-Wise Analysis (Medium)

**Description:** Analyze Netflix content availability across different countries.

| Rank | Country | Titles | Share |
|------|---------|--------|-------|
| 1 | United States | 3,240 | 38.1% |
| 2 | India | 1,056 | 12.4% |
| 3 | United Kingdom | 638 | 7.5% |
| 4 | Pakistan | 420 | 4.9% |
| 5 | Canada | 271 | 3.2% |

**Key Insight:** US dominates (38.1%), but India and UK show strong localization.

**Outputs:**
- `reports/country_top10_bar_chart.png`
- `reports/country_distribution_concentration.png`
- `reports/task3_country_insights.md`

**Script:** `scripts/country_analysis.py`

---

### Task 4 – Release Year Trends (Medium)

**Description:** Analyze how Netflix content production has changed over time.

| Period | Trend | Avg Titles/Year |
|--------|-------|-----------------|
| 1925–1990 | Minimal activity | < 10 |
| 1990–2009 | Gradual growth | 20–50 |
| 2010–2019 | EXPLOSIVE GROWTH | 100–1,100 |
| 2020–2021 | Decline (partial data) | 953–592 |

**Key Insight:** Explosive growth peaked in 2018 (1,144 titles). 2021 decline is due to partial-year data.

**Outputs:**
- `reports/release_year_line_chart.png`
- `reports/release_year_bar_chart_modern.png`
- `reports/release_year_summary.txt`

**Script:** `scripts/release_year_analysis.py`

---

### Task 5 – Rating & Genre Analysis (Advanced)

**Description:** Examine content ratings and genres to understand audience targeting.

| Category | Percentage |
|----------|------------|
| Adult/Mature | 46.5% |
| Teen/Young Adult | 39.9% |
| Children/Family | 13.6% |

**Key Insight:** Adult content dominates (46.5%). Only 13.6% targets families.

**Top Genres:**
1. International Movies (2,751)
2. Dramas (2,423)
3. Comedies (1,673)

**Outputs:**
- `reports/rating_top15_bar.png`
- `reports/rating_category_pie.png`
- `reports/genre_top15_barh.png`
- `reports/rating_by_type_stacked.png`
- `reports/rating_by_decade_heatmap.png`
- `reports/task5_rating_genre_insights.md`

**Script:** `scripts/rating_genre_analysis.py`

---

### Task 6 – Business Insights Report (Advanced)

**Description:** Create a comprehensive business intelligence report from the Netflix dataset.

| Component | Description |
|-----------|-------------|
| Dashboard | 6-panel Power BI dashboard |
| Executive Summary | Text and Markdown reports |
| Recommendations | 5 strategic recommendations |

**Outputs:**
- `reports/business_dashboard.png`
- `reports/business_insights_report.md`
- `reports/business_insights_report.txt`
- `FINAL_REPORT.md`

**Script:** `scripts/business_insights_report.py`

---

## Power BI Dashboard Features

### KPI Cards
- Total Titles
- Movies Count
- TV Shows Count
- Peak Year
- Top Rating
- Top Country

### Visualizations
1. Content Type Split – Pie chart (Movies vs TV Shows)
2. Top 5 Ratings – Bar chart
3. Audience Segmentation – Pie chart (Adult/Teen/Family)
4. Release Year Trend – Line chart (1990–2021)
5. Top 10 Genres – Horizontal bar chart
6. Top 5 Countries – Bar chart

### Interactive Slicers (Filters)
- Type (Movies / TV Shows)
- Rating (All rating categories)
- Release Year (Range slider)
- Country (Multi-select dropdown)

---

## Strategic Recommendations

| # | Recommendation | Supporting Data | Priority |
|---|----------------|-----------------|----------|
| 1 | Increase TV Show investment | TV Shows grew 592% since 2012, drive retention | High |
| 2 | Expand Family & Children content | Only 13.6% of catalog is family-friendly | Medium |
| 3 | Strengthen international production | India (#2) and Korea (#7) show proven demand | High |
| 4 | Diversify genres | International Movies & Dramas are saturated | Low |
| 5 | Monitor post-COVID trends | 2021 data is partial; track 2022+ for clarity | Medium |

---

## Reports Generated

| Report | Format | Location |
|--------|--------|----------|
| Executive Summary | TXT | `reports/business_insights_report.txt` |
| Executive Summary | MD | `reports/business_insights_report.md` |
| Final Project Report | MD | `FINAL_REPORT.md` |
| Content Type Insights | MD | `reports/task2_content_type_insights.md` |
| Country Insights | MD | `reports/task3_country_insights.md` |
| Rating & Genre Insights | MD | `reports/task5_rating_genre_insights.md` |
| Release Year Summary | TXT | `reports/release_year_summary.txt` |

---

## How to Run the Complete Analysis

### Method 1: Run All Scripts Sequentially

```bash
python scripts/data_cleaning.py
python scripts/content_type_analysis.py
python scripts/country_analysis.py
python scripts/release_year_analysis.py
python scripts/rating_genre_analysis.py
python scripts/business_insights_report.py
```

### Method 2: Run Individual Scripts

```bash
# Task 1 - Data Cleaning
python scripts/data_cleaning.py

# Task 2 - Content Type
python scripts/content_type_analysis.py

# Task 3 - Country Analysis
python scripts/country_analysis.py

# Task 4 - Release Year Trends
python scripts/release_year_analysis.py

# Task 5 - Rating & Genre
python scripts/rating_genre_analysis.py

# Task 6 - Business Insights
python scripts/business_insights_report.py
```

---

## Visual Preview

The `reports/` folder contains all charts. Key highlights:

| Chart | Description |
|-------|-------------|
| `content_type_pie_chart.png` | Content split (Movies vs TV Shows) |
| `country_top10_bar_chart.png` | Top 10 producing countries |
| `release_year_line_chart.png` | Historical trend (1925–2021) |
| `rating_category_pie.png` | Audience segmentation |
| `business_dashboard.png` | Consolidated dashboard |

---

## Documentation

| File | Description |
|------|-------------|
| `FINAL_REPORT.md` | Complete project report with methodology, findings, and recommendations |
| `README.md` | Project overview and setup instructions |
| `requirements.txt` | Python dependencies |

---

## Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## Author

**Neha**  
Data Analysis Using Python Intern  
Auspify Technologies Internship Program  
August 2026

---

## Acknowledgments

- Auspify Technologies for providing this internship opportunity
- Dataset: Netflix Titles (Kaggle)
- Power BI for interactive dashboards
- Python libraries: Pandas, Matplotlib, Seaborn

---

## Contact

For questions or feedback:
- Email: [your.email@example.com]
- LinkedIn: [Your LinkedIn Profile]
- GitHub: [Your GitHub Profile]

---

## Support

If you find this project useful, please star the repository on GitHub!

---

## Quick Links

- Project Repository: https://github.com/your-username/netflix-data-analysis
- Final Report: FINAL_REPORT.md
- Power BI Dashboard: dashboards/netflixdahsboard.pdf

---

## Conclusion

This project successfully completes all 6 tasks of the Data Analysis Using Python Internship Program at Auspify Technologies. By combining Python analytics with a Power BI dashboard, we delivered actionable insights that can guide content investment decisions for Netflix.

**Key Takeaway:** Netflix should shift investment toward TV Shows and family content while expanding international production to maintain its competitive advantage in the streaming market.

---

## Task Completion Summary

| Task | Level | Status | Key Output |
|------|-------|--------|------------|
| Task 1 | Easy | Complete | Cleaned dataset (8,786 rows x 12 cols) |
| Task 2 | Easy | Complete | 3 visualizations + insights report |
| Task 3 | Medium | Complete | 2 visualizations + insights report |
| Task 4 | Medium | Complete | 2 visualizations + summary report |
| Task 5 | Advanced | Complete | 5 visualizations + insights report |
| Task 6 | Advanced | Complete | Dashboard + executive summary + final report |

**All 6 tasks completed successfully.**

---

## Skills Demonstrated

| Category | Skills |
|----------|--------|
| Data Processing | Pandas, NumPy, Data Cleaning, Data Transformation |
| Data Visualization | Matplotlib, Seaborn, Power BI |
| Analysis | Exploratory Data Analysis, Time Series Analysis, Trend Identification |
| Business Intelligence | Dashboard Creation, Data Storytelling, Executive Reporting |
| Professional | Project Documentation, GitHub, Report Writing |

---

*This README was prepared for the Data Analysis Using Python Internship Program at Auspify Technologies.*
```
