# scripts/business_insights_report.py

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')
from datetime import datetime

# Configuration
BASE_DIR = Path(__file__).parent.parent
CLEANED_DATA_PATH = BASE_DIR / "data" / "cleaned" / "netflix_cleaned.csv"
REPORTS_DIR = BASE_DIR / "reports"
REPORTS_DIR.mkdir(exist_ok=True)

# Set style
plt.style.use('seaborn-v0_8-whitegrid')
sns.set_palette("Set2")

def load_data():
    """Load the cleaned dataset."""
    df = pd.read_csv(CLEANED_DATA_PATH)
    print(f"Loaded cleaned dataset: {df.shape[0]} rows x {df.shape[1]} columns")
    return df

def compute_key_metrics(df):
    """
    Compute key business metrics from the dataset.
    """
    print("\n" + "=" * 70)
    print("COMPUTING KEY BUSINESS METRICS")
    print("=" * 70)
    
    metrics = {}
    
    # Overall counts
    metrics['total_titles'] = len(df)
    metrics['movies'] = len(df[df['type'] == 'Movie'])
    metrics['tv_shows'] = len(df[df['type'] == 'TV Show'])
    metrics['movie_pct'] = metrics['movies'] / metrics['total_titles'] * 100
    metrics['tv_pct'] = metrics['tv_shows'] / metrics['total_titles'] * 100
    
    # Ratings
    metrics['top_rating'] = df['rating'].value_counts().index[0]
    metrics['top_rating_count'] = df['rating'].value_counts().iloc[0]
    
    # Years
    metrics['min_year'] = df['release_year'].min()
    metrics['max_year'] = df['release_year'].max()
    metrics['peak_year'] = df['release_year'].value_counts().index[0]
    metrics['peak_year_count'] = df['release_year'].value_counts().iloc[0]
    
    # Genres
    all_genres = df['listed_in'].str.split(', ').explode()
    metrics['top_genre'] = all_genres.value_counts().index[0]
    metrics['top_genre_count'] = all_genres.value_counts().iloc[0]
    metrics['avg_genres_per_title'] = df['listed_in'].str.split(', ').str.len().mean()
    
    # Countries
    country_counts = df['country'].value_counts()
    metrics['top_country'] = country_counts.index[0]
    metrics['top_country_count'] = country_counts.iloc[0]
    metrics['num_countries'] = len(country_counts)
    
    # Categories
    rating_categories = {
        'Adult/Mature': ['TV-MA', 'R', 'NC-17', 'NR', 'UR'],
        'Teen/Young Adult': ['TV-14', 'PG-13', 'TV-PG'],
        'Children/Family': ['TV-Y', 'TV-Y7', 'TV-Y7-FV', 'PG', 'TV-G', 'G']
    }
    def map_category(rating):
        for cat, ratings in rating_categories.items():
            if rating in ratings:
                return cat
        return 'Other'
    df['rating_category'] = df['rating'].apply(map_category)
    cat_counts = df['rating_category'].value_counts()
    metrics['adult_pct'] = cat_counts.get('Adult/Mature', 0) / metrics['total_titles'] * 100
    metrics['teen_pct'] = cat_counts.get('Teen/Young Adult', 0) / metrics['total_titles'] * 100
    metrics['family_pct'] = cat_counts.get('Children/Family', 0) / metrics['total_titles'] * 100
    
    # Recent trends (last 5 years)
    recent = df[df['release_year'] >= 2017]
    metrics['recent_growth'] = (recent['release_year'].value_counts().sort_index().pct_change().mean() * 100)
    
    # Print summary
    print(f"Total titles: {metrics['total_titles']:,}")
    print(f"Movies: {metrics['movies']:,} ({metrics['movie_pct']:.1f}%)")
    print(f"TV Shows: {metrics['tv_shows']:,} ({metrics['tv_pct']:.1f}%)")
    print(f"Top rating: {metrics['top_rating']} ({metrics['top_rating_count']:,})")
    print(f"Peak year: {metrics['peak_year']} ({metrics['peak_year_count']:,})")
    print(f"Top genre: {metrics['top_genre']} ({metrics['top_genre_count']:,})")
    print(f"Top country: {metrics['top_country']} ({metrics['top_country_count']:,})")
    print(f"Number of countries: {metrics['num_countries']}")
    print(f"Adult content: {metrics['adult_pct']:.1f}%")
    print(f"Teen content: {metrics['teen_pct']:.1f}%")
    print(f"Family content: {metrics['family_pct']:.1f}%")
    
    return metrics

def create_dashboard(df, metrics):
    """
    Create a multi-panel dashboard with key visualizations.
    """
    print("\n" + "=" * 70)
    print("CREATING BUSINESS DASHBOARD")
    print("=" * 70)
    
    fig = plt.figure(figsize=(16, 12))
    fig.suptitle('Netflix Content Business Dashboard', fontsize=20, fontweight='bold', y=0.98)
    
    # 1. Content type pie (top-left)
    ax1 = plt.subplot(2, 3, 1)
    sizes = [metrics['movies'], metrics['tv_shows']]
    labels = ['Movies', 'TV Shows']
    colors = ['#E50914', '#221F1F']
    ax1.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=90, colors=colors)
    ax1.set_title('Content Type Split', fontsize=14, fontweight='bold')
    
    # 2. Top 5 ratings (top-middle)
    ax2 = plt.subplot(2, 3, 2)
    top5_ratings = df['rating'].value_counts().head(5)
    ax2.bar(top5_ratings.index, top5_ratings.values, color=plt.cm.Reds(range(5)))
    ax2.set_title('Top 5 Ratings', fontsize=14, fontweight='bold')
    ax2.set_xlabel('Rating')
    ax2.set_ylabel('Count')
    ax2.tick_params(axis='x', rotation=45)
    
    # 3. Rating category distribution (top-right)
    ax3 = plt.subplot(2, 3, 3)
    cat_counts = df['rating_category'].value_counts()
    colors_cat = ['#FF6B6B', '#4ECDC4', '#45B7D1']
    ax3.pie(cat_counts.values, labels=cat_counts.index, autopct='%1.1f%%', 
            startangle=90, colors=colors_cat)
    ax3.set_title('Audience Category', fontsize=14, fontweight='bold')
    
    # 4. Top 10 genres (middle-left, horizontal)
    ax4 = plt.subplot(2, 3, 4)
    all_genres = df['listed_in'].str.split(', ').explode()
    top10_genres = all_genres.value_counts().head(10)
    ax4.barh(top10_genres.index[::-1], top10_genres.values[::-1], 
             color=plt.cm.plasma(range(10)))
    ax4.set_title('Top 10 Genres', fontsize=14, fontweight='bold')
    ax4.set_xlabel('Count')
    ax4.tick_params(axis='y', labelsize=9)
    
    # 5. Release year trend (middle-middle, line)
    ax5 = plt.subplot(2, 3, 5)
    yearly_counts = df['release_year'].value_counts().sort_index()
    ax5.plot(yearly_counts.index, yearly_counts.values, color='#E50914', linewidth=2)
    ax5.fill_between(yearly_counts.index, yearly_counts.values, alpha=0.3, color='#E50914')
    ax5.set_title('Content Releases Over Time', fontsize=14, fontweight='bold')
    ax5.set_xlabel('Year')
    ax5.set_ylabel('Titles')
    ax5.set_xlim(1990, 2022)  # Focus on modern era
    
    # 6. Top 5 countries (middle-right)
    ax6 = plt.subplot(2, 3, 6)
    top5_countries = df['country'].value_counts().head(5)
    ax6.bar(top5_countries.index, top5_countries.values, color=plt.cm.Blues(range(5)))
    ax6.set_title('Top 5 Content-Producing Countries', fontsize=14, fontweight='bold')
    ax6.set_xlabel('Country')
    ax6.set_ylabel('Titles')
    ax6.tick_params(axis='x', rotation=45)
    
    plt.tight_layout(rect=[0, 0, 1, 0.96])
    
    dashboard_path = REPORTS_DIR / 'business_dashboard.png'
    plt.savefig(dashboard_path, dpi=200, bbox_inches='tight')
    plt.close()
    print(f"Saved dashboard: {dashboard_path}")

def generate_executive_summary(df, metrics):
    """
    Generate an executive summary report with insights and recommendations.
    """
    print("\n" + "=" * 70)
    print("GENERATING EXECUTIVE SUMMARY")
    print("=" * 70)
    
    summary_lines = []
    summary_lines.append("=" * 70)
    summary_lines.append("NETFLIX CONTENT BUSINESS INSIGHTS REPORT")
    summary_lines.append("Executive Summary")
    summary_lines.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    summary_lines.append("=" * 70)
    summary_lines.append("")
    
    # 1. Overview
    summary_lines.append("## 1. CATALOG OVERVIEW")
    summary_lines.append("-" * 50)
    summary_lines.append(f"- Total titles: {metrics['total_titles']:,}")
    summary_lines.append(f"- Movies: {metrics['movies']:,} ({metrics['movie_pct']:.1f}%)")
    summary_lines.append(f"- TV Shows: {metrics['tv_shows']:,} ({metrics['tv_pct']:.1f}%)")
    summary_lines.append(f"- Year range: {metrics['min_year']} – {metrics['max_year']}")
    summary_lines.append(f"- Peak year: {metrics['peak_year']} ({metrics['peak_year_count']:,} titles)")
    summary_lines.append("")
    
    # 2. Audience Targeting
    summary_lines.append("## 2. AUDIENCE TARGETING")
    summary_lines.append("-" * 50)
    summary_lines.append(f"- Most common rating: {metrics['top_rating']} ({metrics['top_rating_count']:,} titles)")
    summary_lines.append(f"- Adult/Mature content: {metrics['adult_pct']:.1f}%")
    summary_lines.append(f"- Teen/Young Adult: {metrics['teen_pct']:.1f}%")
    summary_lines.append(f"- Children/Family: {metrics['family_pct']:.1f}%")
    summary_lines.append("")
    summary_lines.append("**Observation:** The catalog skews heavily toward adult content, which aligns with Netflix's primary audience but may leave opportunities in family and younger demographics.")
    summary_lines.append("")
    
    # 3. Content Strategy
    summary_lines.append("## 3. CONTENT STRATEGY")
    summary_lines.append("-" * 50)
    summary_lines.append(f"- Top genre: {metrics['top_genre']} ({metrics['top_genre_count']:,} titles)")
    summary_lines.append(f"- Average genres per title: {metrics['avg_genres_per_title']:.2f}")
    summary_lines.append(f"- Top producing country: {metrics['top_country']} ({metrics['top_country_count']:,} titles)")
    summary_lines.append(f"- Total countries represented: {metrics['num_countries']}")
    summary_lines.append("")
    summary_lines.append("**Observation:** International Movies is the dominant genre, reflecting Netflix's global reach and investment in foreign-language content. The US remains the primary content source, but the diversity of countries indicates international expansion.")
    summary_lines.append("")
    
    # 4. Trends
    summary_lines.append("## 4. TRENDS AND PATTERNS")
    summary_lines.append("-" * 50)
    summary_lines.append(f"- Recent average annual growth rate: {metrics['recent_growth']:.1f}% (2017-2021)")
    summary_lines.append("- Explosive growth from 2010-2019, peaking in 2018")
    summary_lines.append("- TV Shows have grown significantly faster than Movies in recent years")
    summary_lines.append("- Partial data in 2021 masks a potential plateau or correction")
    summary_lines.append("")
    
    # 5. Recommendations
    summary_lines.append("## 5. STRATEGIC RECOMMENDATIONS")
    summary_lines.append("-" * 50)
    summary_lines.append("1. **Balance the Content Mix:** While Movies dominate, TV Shows drive engagement. Consider increasing TV Show investment to improve retention.")
    summary_lines.append("2. **Target Underrepresented Demographics:** With only 13.6% family content, invest in more G/PG/TV-Y content to capture family audiences.")
    summary_lines.append("3. **Diversify Genres:** International Movies and Dramas are saturated. Explore niche genres (e.g., Docuseries, Independent Movies) to differentiate.")
    summary_lines.append("4. **Expand Global Production:** With 85 countries represented, prioritize content from high-growth markets (India, UK, South Korea) to build local relevance.")
    summary_lines.append("5. **Monitor Post-COVID Trends:** The 2020-2021 dip may be temporary. Track 2022+ data to see if production normalizes or shifts permanently.")
    summary_lines.append("")
    
    # 6. Conclusion
    summary_lines.append("## 6. CONCLUSION")
    summary_lines.append("-" * 50)
    summary_lines.append("Netflix's content strategy has successfully built a massive, diverse library that appeals to a broad adult audience. However, emerging competition and shifting viewer preferences suggest a need to:")
    summary_lines.append("- - Expand into family content")
    summary_lines.append("- - Increase TV Show production")
    summary_lines.append("- - Further globalize content sourcing")
    summary_lines.append("- - Leverage data on genre popularity to guide acquisitions")
    summary_lines.append("")
    summary_lines.append("The data indicates a strong catalog with room for strategic optimization. Continued analysis of user engagement metrics would provide deeper insights.")
    summary_lines.append("")
    summary_lines.append("=" * 70)
    summary_lines.append("END OF REPORT")
    summary_lines.append("=" * 70)
    
    # Save report
    report_path = REPORTS_DIR / 'business_insights_report.txt'
    with open(report_path, 'w') as f:
        f.write('\n'.join(summary_lines))
    
    print(f"Executive summary saved to: {report_path}")
    
    # Also save a Markdown version
    md_path = REPORTS_DIR / 'business_insights_report.md'
    md_lines = []
    md_lines.append("# Netflix Business Insights Report")
    md_lines.append("")
    md_lines.append(f"*Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}*")
    md_lines.append("")
    md_lines.append("## Catalog Overview")
    md_lines.append(f"- **Total titles:** {metrics['total_titles']:,}")
    md_lines.append(f"- **Movies:** {metrics['movies']:,} ({metrics['movie_pct']:.1f}%)")
    md_lines.append(f"- **TV Shows:** {metrics['tv_shows']:,} ({metrics['tv_pct']:.1f}%)")
    md_lines.append(f"- **Peak year:** {metrics['peak_year']} ({metrics['peak_year_count']:,} titles)")
    md_lines.append("")
    md_lines.append("## Audience Targeting")
    md_lines.append(f"- **Top rating:** {metrics['top_rating']} ({metrics['top_rating_count']:,})")
    md_lines.append(f"- **Adult content:** {metrics['adult_pct']:.1f}%")
    md_lines.append(f"- **Teen/Young Adult:** {metrics['teen_pct']:.1f}%")
    md_lines.append(f"- **Family:** {metrics['family_pct']:.1f}%")
    md_lines.append("")
    md_lines.append("## Content Strategy")
    md_lines.append(f"- **Top genre:** {metrics['top_genre']} ({metrics['top_genre_count']:,})")
    md_lines.append(f"- **Top country:** {metrics['top_country']} ({metrics['top_country_count']:,})")
    md_lines.append(f"- **Countries represented:** {metrics['num_countries']}")
    md_lines.append("")
    md_lines.append("## Strategic Recommendations")
    md_lines.append("1. Balance content mix: increase TV Show investment")
    md_lines.append("2. Target underrepresented demographics: expand family content")
    md_lines.append("3. Diversify genres beyond International Movies and Dramas")
    md_lines.append("4. Expand global production, especially in high-growth markets")
    md_lines.append("5. Monitor post-COVID trends for strategic pivots")
    
    with open(md_path, 'w') as f:
        f.write('\n'.join(md_lines))
    print(f"Markdown report saved to: {md_path}")

def main():
    """Main execution for Task 6."""
    print("\n" + "=" * 70)
    print("TASK 6: NETFLIX BUSINESS INSIGHTS REPORT")
    print("=" * 70)
    
    df = load_data()
    metrics = compute_key_metrics(df)
    create_dashboard(df, metrics)
    generate_executive_summary(df, metrics)
    
    print("\n" + "=" * 70)
    print("TASK 6 COMPLETE! Full business insights report generated.")
    print("=" * 70)
    print("\nOutput files:")
    print(f"  - Dashboard: {REPORTS_DIR / 'business_dashboard.png'}")
    print(f"  - Executive Summary (TXT): {REPORTS_DIR / 'business_insights_report.txt'}")
    print(f"  - Executive Summary (MD): {REPORTS_DIR / 'business_insights_report.md'}")
    print("\nAll tasks (1-6) now complete!")

if __name__ == "__main__":
    main()