
# Netflix Content Strategy
## A Data-Driven Business Intelligence Report

**Project:** Netflix Data Analysis & Visualization  
**Date:** August 2026  
**Tools:** Python (Pandas, Matplotlib, Seaborn) | Power BI  
**Dataset:** 8,786 Netflix Titles (1925–2021)

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Project Overview](#2-project-overview)
3. [Data Preparation](#3-data-preparation)
4. [Content Type Analysis](#4-content-type-analysis)
5. [Country-Wise Analysis](#5-country-wise-analysis)
6. [Release Year Trends](#6-release-year-trends)
7. [Rating & Genre Analysis](#7-rating--genre-analysis)
8. [Strategic Recommendations](#8-strategic-recommendations)
9. [Conclusion](#9-conclusion)
10. [Appendix](#10-appendix)

---

## 1. Executive Summary

This report presents a comprehensive analysis of Netflix's content catalog using data from 8,786 titles spanning 1925 to 2021. The objective was to understand content distribution patterns, geographic production trends, audience targeting strategies, and historical growth trajectories to inform strategic content investment decisions.

### Key Findings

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

### Top 3 Strategic Recommendations

1. **Increase TV Show Investment** – TV Shows drive engagement and retention
2. **Expand Family Content** – Only 13.6% targets children/families
3. **Strengthen International Production** – India, UK, and South Korea show strong growth potential

---

## 2. Project Overview

### 2.1 Business Problem

Netflix operates in an increasingly competitive streaming market. With rivals like Disney+, HBO Max, and Amazon Prime investing heavily in original content, Netflix must optimize its content strategy to:

- **Acquire** new subscribers through compelling content
- **Retain** existing subscribers through engagement
- **Differentiate** from competitors through unique content offerings

### 2.2 Project Objectives

This analysis answers five key business questions:

1. **What is the content mix?** (Movies vs TV Shows)
2. **Where is content produced?** (Geographic distribution)
3. **How has content evolved over time?** (Release year trends)
4. **Who is the target audience?** (Ratings and genres)
5. **What are the strategic implications?** (Recommendations)

### 2.3 Data Source

- **Dataset:** Netflix Titles (Kaggle)
- **Rows:** 8,790 (raw) → 8,786 (cleaned)
- **Columns:** 10 (raw) → 12 (cleaned)
- **Time Range:** 1925–2021
- **Key Attributes:** Type, Title, Director, Country, Date Added, Release Year, Rating, Duration, Genre

---

## 3. Data Preparation

### 3.1 Data Cleaning Process

| Step | Action | Result |
|------|--------|--------|
| 1 | Import raw data | 8,790 rows × 10 columns |
| 2 | Handle missing values | Replaced 2,588 'Not Given' in Director, 287 in Country |
| 3 | Remove duplicates | Removed 4 duplicate records |
| 4 | Standardize columns | Converted Type, Country, Rating to categorical |
| 5 | Date formatting | Converted `date_added` to datetime |
| 6 | Export cleaned data | 8,786 rows × 12 columns |

### 3.2 Final Dataset Structure
netflix_cleaned.csv (8786 rows × 12 columns)
├── show_id : Unique identifier
├── type : Movie / TV Show
├── title : Content title
├── director : Director name (Unknown if missing)
├── country : Producing country (Unknown if missing)
├── date_added : Date added to Netflix
├── release_year : Original release year
├── rating : Content rating (TV-MA, PG-13, etc.)
├── duration : Runtime (minutes) or Seasons
├── listed_in : Genre categories
├── date_added_year: Year added to Netflix
└── date_added_month: Month added to Netflix

text

### 3.3 Data Quality Validation

- ✅ No missing values in core columns
- ✅ No duplicate records remain
- ✅ No "Not Given" placeholders remain
- ✅ `date_added` is proper datetime format
- ✅ 12 columns with appropriate data types

---

## 4. Content Type Analysis

### 4.1 Distribution Overview

| Type | Count | Percentage |
|------|-------|------------|
| Movies | 6,123 | 69.69% |
| TV Shows | 2,663 | 30.31% |

**Key Finding:** Movies dominate the catalog with a 2.3:1 ratio over TV Shows.

### 4.2 Business Interpretation

**Why Movies Dominate:**
- **Lower cost:** Movies are cheaper and faster to license/produce
- **Historical strategy:** Netflix started as a DVD rental service with movies
- **Licensing model:** Easier to acquire movie rights from studios

**Why TV Shows Matter:**
- **Higher engagement:** Binge-watching drives subscriber retention
- **Longer watch time:** Series keep users on the platform longer
- **Original content:** Netflix's original series (Stranger Things, The Crown) are brand drivers

### 4.3 Strategic Implication

While movies provide **breadth** (catalog size), TV Shows provide **depth** (engagement). The current 70/30 split suggests an opportunity to shift investment toward TV Shows to improve retention metrics.

**Chart Reference:** `reports/content_type_pie_chart.png`  
**Full Report:** `reports/task2_content_type_insights.md`

---

## 5. Country-Wise Analysis

### 5.1 Top 10 Producing Countries

| Rank | Country | Titles | Share |
|------|---------|--------|-------|
| 1 | United States | 3,240 | 38.1% |
| 2 | India | 1,056 | 12.4% |
| 3 | United Kingdom | 638 | 7.5% |
| 4 | Pakistan | 420 | 4.9% |
| 5 | Canada | 271 | 3.2% |
| 6 | Japan | 259 | 3.0% |
| 7 | South Korea | 214 | 2.5% |
| 8 | France | 213 | 2.5% |
| 9 | Spain | 182 | 2.1% |
| 10 | Mexico | 138 | 1.6% |

### 5.2 Key Observations

**Concentration Risk:**
- Top 5 countries account for **66.1%** of all titles
- US alone produces **38.1%** of content
- 85 countries represented, but most have minimal presence

**Emerging Markets:**
- **India** (#2) – Strong localization strategy
- **South Korea** (#7) – Growing Korean Wave (K-dramas)
- **Pakistan** (#4) – Surprisingly high representation

### 5.3 Business Implications

1. **Diversification Needed:** Heavy reliance on US content is a concentration risk
2. **Regional Strategy:** India's success suggests replicating this model in other high-growth markets
3. **Untapped Potential:** Many countries with low representation may have high subscriber growth potential

**Chart Reference:** `reports/country_top10_bar_chart.png`  
**Full Report:** `reports/task3_country_insights.md`

---

## 6. Release Year Trends

### 6.1 Historical Evolution

| Period | Characteristics | Avg Titles/Year |
|--------|----------------|-----------------|
| 1925–1990 | Minimal activity | < 10 |
| 1990–2009 | Gradual growth | 20–50 |
| 2010–2019 | EXPLOSIVE GROWTH | 100–1,100 |
| 2020–2021 | Decline (partial data) | 953–592 |

### 6.2 Growth Metrics

**Key Milestones:**
- **2015:** 555 titles (+58.1% YoY)
- **2016:** 901 titles (+62.3% YoY) – Biggest jump
- **2018:** 1,144 titles (PEAK)
- **2019:** 1,029 titles (-10.1% YoY)
- **2020:** 953 titles (-7.4% YoY)
- **2021:** 592 titles (-37.9% YoY)

### 6.3 Content Type Evolution

| Year | Movies | TV Shows | Total |
|------|--------|----------|-------|
| 2012 | 173 | 63 | 236 |
| 2015 | 396 | 159 | 555 |
| 2018 | 766 | 378 | 1,144 |
| 2020 | 517 | 436 | 953 |

**Notable Trend:** TV Shows grew from 63 (2012) to 436 (2020) – **592% growth**.

### 6.4 Business Implications

1. **Content explosion (2010-2019):** Netflix aggressively expanded its catalog
2. **Peak in 2018:** Pre-COVID peak, likely driven by original content push
3. **2020-2021 decline:** COVID production delays + partial 2021 data
4. **TV Shows rising:** Strategic shift toward engagement-driven content

**Important Caveat:** 2021 data is **partial year** – the decline is not a real trend.

**Chart Reference:** `reports/release_year_line_chart.png`  
**Full Report:** `reports/release_year_summary.txt`

---

## 7. Rating & Genre Analysis

### 7.1 Rating Distribution

| Rating | Count | Percentage |
|--------|-------|------------|
| TV-MA | 3,204 | 36.5% |
| TV-14 | 2,155 | 24.5% |
| TV-PG | 861 | 9.8% |
| R | 798 | 9.1% |
| PG-13 | 490 | 5.6% |
| Others | 1,278 | 14.5% |

### 7.2 Audience Segmentation

| Category | Count | Percentage |
|----------|-------|------------|
| Adult/Mature | 4,087 | 46.5% |
| Teen/Young Adult | 3,506 | 39.9% |
| Children/Family | 1,193 | 13.6% |

**Key Finding:** Nearly half (46.5%) of content is targeted at adult/mature audiences.

### 7.3 Top Genres

| Rank | Genre | Count |
|------|-------|-------|
| 1 | International Movies | 2,751 |
| 2 | Dramas | 2,423 |
| 3 | Comedies | 1,673 |
| 4 | International TV Shows | 1,348 |
| 5 | Documentaries | 869 |
| 6 | Action & Adventure | 859 |
| 7 | TV Dramas | 761 |
| 8 | Independent Movies | 755 |
| 9 | Children & Family Movies | 641 |
| 10 | Romantic Movies | 616 |

### 7.4 Ratings by Content Type

**Movies:**
- TV-MA: 2,061
- TV-14: 1,426
- R: 796

**TV Shows:**
- TV-MA: 1,143
- TV-14: 729
- TV-PG: 321

**Ratings Unique to Movies:** G, NC-17, PG, PG-13, UR  
**Ratings Unique to TV Shows:** None (TV Shows share all ratings with Movies)

### 7.5 Business Implications

1. **Adult Focus:** The platform primarily serves adult viewers (TV-MA + R = 45.6%)
2. **Family Gap:** Only 13.6% family content – a significant underserved market
3. **Genre Opportunity:** International Movies and Dramas are saturated; Docuseries and Action have growth potential
4. **TV Show Strategy:** TV Shows lean more toward mature ratings – opportunity for more family-friendly series

**Chart Reference:** 
- `reports/rating_top15_bar.png`
- `reports/rating_category_pie.png`
- `reports/genre_top15_barh.png`
- `reports/rating_by_type_stacked.png`
- `reports/rating_by_decade_heatmap.png`

**Full Report:** `reports/task5_rating_genre_insights.md`

---

## 8. Strategic Recommendations

### Recommendation 1: Rebalance Content Mix

| Action | Rationale | Expected Impact |
|--------|-----------|-----------------|
| Increase TV Show investment from 30% to 40% | TV Shows drive higher engagement and retention | Higher subscriber retention, longer watch time |
| Decrease Movie acquisition (especially low-quality films) | Movies are overrepresented but provide less engagement | Cost savings, improved ROI per title |

**Supporting Data:** TV Shows grew 592% since 2012 while overall growth was 400%.

### Recommendation 2: Expand Family & Children Content

| Action | Rationale | Expected Impact |
|--------|-----------|-----------------|
| Invest in G, PG, TV-Y, TV-Y7 content | Only 13.6% of catalog is family-friendly | Capture the "family movie night" market |
| Acquire more animated and educational content | Compete with Disney+ in family segment | Attract new subscriber segments |

**Supporting Data:** 
- Family content = 13.6% vs Adult = 46.5%
- Disney+ success proves family content drives subscriptions

### Recommendation 3: Strengthen International Production

| Action | Rationale | Expected Impact |
|--------|-----------|-----------------|
| Increase originals in India, South Korea, and UK | These are top-performing international markets | Better localization, higher engagement in key markets |
| Target high-growth markets: Brazil, Mexico, Spain | Currently underrepresented relative to population | New subscriber acquisition |

**Supporting Data:** 
- India: #2 (1,056 titles) – huge growth potential
- South Korea: #7 (214 titles) – Korean Wave is global

### Recommendation 4: Diversify Genre Portfolio

| Action | Rationale | Expected Impact |
|--------|-----------|-----------------|
| Invest more in Docuseries, Thrillers, and Action | International Movies and Dramas are saturated | Differentiate from competitors |
| Reduce investment in saturated genres | Lower ROI on oversaturated categories | Better allocation of content budget |

**Supporting Data:** 
- International Movies: 2,751 titles (saturated)
- Docuseries: 394 titles (opportunity for growth)

### Recommendation 5: Monitor & Adapt Post-COVID Strategy

| Action | Rationale | Expected Impact |
|--------|-----------|-----------------|
| Track 2022+ data for true recovery trends | 2020-2021 data is disrupted by COVID and partial reporting | Informed decision-making for 2022-2025 |
| Prepare for potential shift to "quality over quantity" | Netflix may focus on high-budget content | Better brand perception, higher engagement |

**Supporting Data:** 2021 decline (-37.9%) may be artificially low due to partial year data.

---

## 9. Conclusion

### 9.1 Summary of Findings

Netflix's content catalog is characterized by:

1. **Volume:** Massive catalog of 8,786 titles
2. **Mix:** Movie-heavy (70%) with growing TV Show presence
3. **Geography:** US-centric (38.1%) with strong emerging markets (India, UK, South Korea)
4. **Audience:** Adult-focused (46.5%) with limited family content (13.6%)
5. **History:** Explosive growth (2010-2019) peaking at 1,144 titles (2018)
6. **Genres:** International Movies and Dramas dominate

### 9.2 Key Takeaways

| Strength | Weakness | Opportunity |
|----------|----------|-------------|
| Massive catalog size | Overreliance on Movies | Shift to TV Shows for retention |
| Global reach (85 countries) | US-centric production | Expand international originals |
| Adult content expertise | Underrepresented family content | Capture family market |
| Genre variety | Saturated genres | Invest in emerging genres |

### 9.3 Future Work

This analysis can be extended with:

1. **Engagement Data:** Combine with viewership data (watch time, completion rates)
2. **Financial Data:** Content production costs vs. subscriber growth
3. **Competitive Analysis:** Compare with Disney+, Amazon Prime, HBO Max
4. **Sentiment Analysis:** Analyze viewer reviews and ratings
5. **Recommendation Engine:** Build ML model to suggest content investments

---

## 10. Appendix

### 10.1 Project Structure
netflix_project/
├── dashboards/
│ ├── netflixdahsboard.pbit # Power BI template
│ └── netflixdahsboard.pdf # Dashboard export
├── data/
│ ├── cleaned/
│ │ └── netflix_cleaned.csv # 8,786 rows × 12 columns
│ └── raw/
│ └── netflix_raw.csv # Original dataset
├── notebooks/ # Jupyter notebooks (optional)
├── reports/ # All visualizations & summaries
│ ├── business_dashboard.png
│ ├── business_insights_report.md
│ ├── business_insights_report.txt
│ ├── content_type_bar_chart.png
│ ├── content_type_count_plot.png
│ ├── content_type_pie_chart.png
│ ├── country_distribution_concentration.png
│ ├── country_top10_bar_chart.png
│ ├── genre_top15_barh.png
│ ├── rating_by_decade_heatmap.png
│ ├── rating_by_type_stacked.png
│ ├── rating_category_pie.png
│ ├── rating_top15_bar.png
│ ├── release_year_bar_chart_modern.png
│ ├── release_year_line_chart.png
│ ├── release_year_summary.txt
│ ├── task2_content_type_insights.md
│ ├── task3_country_insights.md
│ └── task5_rating_genre_insights.md
└── scripts/ # All Python scripts
├── business_insights_report.py
├── content_type_analysis.py
├── country_analysis.py
├── data_cleaning.py
├── rating_genre_analysis.py
└── release_year_analysis.py

text

### 10.2 Technologies Used

| Category | Tools |
|----------|-------|
| Data Processing | Python, Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn, Power BI |
| Development | VS Code, Jupyter |
| Version Control | Git, GitHub |
| Documentation | Markdown, PDF |

### 10.3 Key DAX Measures (Power BI)

```DAX
Total Titles = COUNTROWS('netflix_cleaned')

Movies Count = CALCULATE([Total Titles], 'netflix_cleaned'[type] = "Movie")

TV Shows Count = CALCULATE([Total Titles], 'netflix_cleaned'[type] = "TV Show")

Movie % = DIVIDE([Movies Count], [Total Titles])

TV Show % = DIVIDE([TV Shows Count], [Total Titles])

Peak Year = 
VAR MaxCount = MAXX(ALL('netflix_cleaned'[release_year]), CALCULATE([Total Titles]))
RETURN
MINX(FILTER(ALL('netflix_cleaned'[release_year]), CALCULATE([Total Titles]) = MaxCount), [release_year])
```

### 10.4 Key Python Scripts
```
Script	Function
data_cleaning.py	Import, clean, and export dataset
content_type_analysis.py	Analyze Movies vs TV Shows
country_analysis.py	Geographic content distribution
release_year_analysis.py	Temporal trends and patterns
rating_genre_analysis.py	Audience targeting analysis
business_insights_report.py	Consolidate all findings
```

### 10.5 References
``` Dataset Source: Netflix Titles 

Power BI Documentation: Microsoft Power BI

Python Libraries: Pandas, Matplotlib, Seaborn

Methodology: Business Intelligence and Data Storytelling frameworks
```

---
# End of Report
This report represents a comprehensive analysis of Netflix's content catalog. All findings are based on the available dataset and should be validated with additional business context before making investment decisions.

---

Prepared by: Neha
Date: August 2026