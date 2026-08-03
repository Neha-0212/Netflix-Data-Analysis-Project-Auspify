
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')

# Configuration
BASE_DIR = Path(__file__).parent.parent
CLEANED_DATA_PATH = BASE_DIR / "data" / "cleaned" / "netflix_cleaned.csv"
REPORTS_DIR = BASE_DIR / "reports"
REPORTS_DIR.mkdir(exist_ok=True)

# Set plot style
plt.style.use('seaborn-v0_8-whitegrid')
sns.set_palette("Set2")

def load_data():
    """Load the cleaned Netflix dataset."""
    df = pd.read_csv(CLEANED_DATA_PATH)
    print(f"Loaded cleaned dataset: {df.shape[0]} rows x {df.shape[1]} columns")
    return df

def analyze_rating_distribution(df):
    """
    Step 1: Analyze rating categories.
    """
    print("\n" + "=" * 70)
    print("STEP 1: RATING DISTRIBUTION ANALYSIS")
    print("=" * 70)
    
    # Rating counts
    rating_counts = df['rating'].value_counts()
    rating_pct = df['rating'].value_counts(normalize=True) * 100
    
    # Create rating summary DataFrame
    rating_summary = pd.DataFrame({
        'count': rating_counts,
        'percentage': rating_pct
    })
    
    # Categorize ratings
    rating_categories = {
        'Adult/Mature': ['TV-MA', 'R', 'NC-17', 'NR', 'UR'],
        'Teen/Young Adult': ['TV-14', 'PG-13', 'TV-PG'],
        'Children/Family': ['TV-Y', 'TV-Y7', 'TV-Y7-FV', 'PG', 'TV-G', 'G']
    }
    
    # Map ratings to categories
    def map_rating_category(rating):
        for category, ratings in rating_categories.items():
            if rating in ratings:
                return category
        return 'Other'
    
    df['rating_category'] = df['rating'].apply(map_rating_category)
    
    print(f"\nTotal unique ratings: {len(rating_counts)}")
    print(f"Most common rating: {rating_counts.index[0]} ({rating_counts.iloc[0]:,} titles)")
    print(f"Least common rating: {rating_counts.index[-1]} ({rating_counts.iloc[-1]} titles)")
    
    print("\n--- Top 10 Ratings ---")
    print(rating_summary.head(10).to_string())
    
    print("\n--- Rating Categories ---")
    category_counts = df['rating_category'].value_counts()
    category_pct = df['rating_category'].value_counts(normalize=True) * 100
    category_summary = pd.DataFrame({
        'count': category_counts,
        'percentage': category_pct
    })
    print(category_summary.to_string())
    
    return df, rating_summary, category_summary

def analyze_genre_distribution(df):
    """
    Step 2: Identify the most common genres.
    """
    print("\n" + "=" * 70)
    print("STEP 2: GENRE DISTRIBUTION ANALYSIS")
    print("=" * 70)
    
    # Split genres (listed_in column contains multiple genres)
    all_genres = df['listed_in'].str.split(', ').explode()
    genre_counts = all_genres.value_counts()
    genre_pct = all_genres.value_counts(normalize=True) * 100
    
    # Create genre summary
    genre_summary = pd.DataFrame({
        'count': genre_counts,
        'percentage': genre_pct
    })
    
    print(f"\nTotal unique genres: {len(genre_counts)}")
    print(f"Most common genre: {genre_counts.index[0]} ({genre_counts.iloc[0]:,} titles)")
    
    print("\n--- Top 15 Genres ---")
    print(genre_summary.head(15).to_string())
    
    # Calculate genre diversity per title
    df['genre_count'] = df['listed_in'].str.split(', ').str.len()
    print(f"\nAverage genres per title: {df['genre_count'].mean():.2f}")
    print(f"Max genres in one title: {df['genre_count'].max()}")
    print(f"Titles with single genre: {(df['genre_count'] == 1).sum():,} ({(df['genre_count'] == 1).sum()/len(df)*100:.1f}%)")
    
    return df, genre_summary

def compare_ratings_by_type(df):
    """
    Step 3: Compare ratings across content types.
    """
    print("\n" + "=" * 70)
    print("STEP 3: RATINGS BY CONTENT TYPE")
    print("=" * 70)
    
    # Cross-tabulation of rating vs type
    rating_type_crosstab = pd.crosstab(df['rating'], df['type'], normalize='index') * 100
    rating_type_counts = pd.crosstab(df['rating'], df['type'])
    
    print("\n--- Rating Distribution by Type (Percentages) ---")
    print(rating_type_crosstab.round(1).to_string())
    
    # Identify ratings unique to each type
    movie_ratings = set(df[df['type'] == 'Movie']['rating'].unique())
    tv_ratings = set(df[df['type'] == 'TV Show']['rating'].unique())
    
    movie_only = movie_ratings - tv_ratings
    tv_only = tv_ratings - movie_ratings
    common = movie_ratings.intersection(tv_ratings)
    
    print(f"\nRatings found only in Movies: {sorted(movie_only)}")
    print(f"Ratings found only in TV Shows: {sorted(tv_only)}")
    print(f"Common ratings: {sorted(common)}")
    
    # Top ratings by type
    print("\n--- Top 5 Ratings by Type ---")
    print("\nMovies:")
    print(df[df['type'] == 'Movie']['rating'].value_counts().head(5).to_string())
    print("\nTV Shows:")
    print(df[df['type'] == 'TV Show']['rating'].value_counts().head(5).to_string())
    
    return rating_type_crosstab, rating_type_counts

def create_visualizations(df, rating_summary, genre_summary, category_summary):
    """
    Step 4: Create visualizations.
    """
    print("\n" + "=" * 70)
    print("STEP 4: CREATE VISUALIZATIONS")
    print("=" * 70)
    
    # Visualization 1: Top 15 Ratings
    fig, ax = plt.subplots(figsize=(12, 6))
    top_ratings = rating_summary.head(15)
    bars = ax.bar(top_ratings.index, top_ratings['count'], color=plt.cm.viridis(range(len(top_ratings))))
    ax.set_title('Top 15 Content Ratings on Netflix', fontsize=14, fontweight='bold')
    ax.set_xlabel('Rating')
    ax.set_ylabel('Number of Titles')
    ax.axhline(y=rating_summary['count'].mean(), color='red', linestyle='--', 
               label=f'Average: {rating_summary["count"].mean():.0f}')
    ax.legend()
    plt.xticks(rotation=45)
    plt.tight_layout()
    path1 = REPORTS_DIR / 'rating_top15_bar.png'
    plt.savefig(path1, dpi=150)
    plt.close()
    print(f"Saved: {path1}")
    
    # Visualization 2: Rating Categories (Pie Chart)
    fig, ax = plt.subplots(figsize=(8, 8))
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A']
    ax.pie(category_summary['count'], labels=category_summary.index, 
           autopct='%1.1f%%', startangle=90, colors=colors)
    ax.set_title('Content Ratings by Category', fontsize=14, fontweight='bold')
    plt.tight_layout()
    path2 = REPORTS_DIR / 'rating_category_pie.png'
    plt.savefig(path2, dpi=150)
    plt.close()
    print(f"Saved: {path2}")
    
    # Visualization 3: Top 15 Genres
    fig, ax = plt.subplots(figsize=(12, 6))
    top_genres = genre_summary.head(15)
    bars = ax.barh(top_genres.index[::-1], top_genres['count'][::-1], 
                   color=plt.cm.plasma(range(len(top_genres))))
    ax.set_title('Top 15 Genres on Netflix', fontsize=14, fontweight='bold')
    ax.set_xlabel('Number of Titles')
    ax.set_ylabel('Genre')
    plt.tight_layout()
    path3 = REPORTS_DIR / 'genre_top15_barh.png'
    plt.savefig(path3, dpi=150)
    plt.close()
    print(f"Saved: {path3}")
    
    # Visualization 4: Ratings by Content Type (Stacked Bar)
    rating_type_crosstab = pd.crosstab(df['rating'], df['type'])
    top_ratings = rating_type_crosstab.sum(axis=1).sort_values(ascending=False).head(10).index
    
    fig, ax = plt.subplots(figsize=(12, 6))
    rating_type_crosstab.loc[top_ratings].plot(kind='bar', ax=ax)
    ax.set_title('Top 10 Ratings by Content Type', fontsize=14, fontweight='bold')
    ax.set_xlabel('Rating')
    ax.set_ylabel('Number of Titles')
    ax.legend(title='Type')
    plt.xticks(rotation=45)
    plt.tight_layout()
    path4 = REPORTS_DIR / 'rating_by_type_stacked.png'
    plt.savefig(path4, dpi=150)
    plt.close()
    print(f"Saved: {path4}")
    
    # Visualization 5: Heatmap - Rating vs Release Decade
    df['decade'] = (df['release_year'] // 10) * 10
    decade_rating_crosstab = pd.crosstab(df['decade'], df['rating_category'])
    # Filter to decades with meaningful data
    valid_decades = decade_rating_crosstab.sum(axis=1) > 100
    decade_rating_crosstab = decade_rating_crosstab[valid_decades]
    
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.heatmap(decade_rating_crosstab, annot=True, fmt='d', cmap='YlOrRd', 
                ax=ax, cbar_kws={'label': 'Number of Titles'})
    ax.set_title('Rating Category Distribution by Release Decade', fontsize=14, fontweight='bold')
    ax.set_xlabel('Rating Category')
    ax.set_ylabel('Decade')
    plt.tight_layout()
    path5 = REPORTS_DIR / 'rating_by_decade_heatmap.png'
    plt.savefig(path5, dpi=150)
    plt.close()
    print(f"Saved: {path5}")

def generate_insights(df, rating_summary, genre_summary, category_summary, 
                      rating_type_crosstab, rating_type_counts):
    """
    Step 5: Generate business insights.
    """
    print("\n" + "=" * 70)
    print("STEP 5: INSIGHTS AND RECOMMENDATIONS")
    print("=" * 70)
    
    # Create insights report
    insights = []
    insights.append("# Netflix Content Rating & Genre Analysis - Insights Report")
    insights.append("=" * 60 + "\n")
    
    # Rating insights
    insights.append("## RATING INSIGHTS\n")
    insights.append(f"### Most Common Ratings")
    insights.append(f"- Top rating: {rating_summary.index[0]} ({rating_summary.iloc[0]['count']:,} titles, {rating_summary.iloc[0]['percentage']:.1f}%)")
    insights.append(f"- Second: {rating_summary.index[1]} ({rating_summary.iloc[1]['count']:,} titles, {rating_summary.iloc[1]['percentage']:.1f}%)")
    insights.append(f"- Third: {rating_summary.index[2]} ({rating_summary.iloc[2]['count']:,} titles, {rating_summary.iloc[2]['percentage']:.1f}%)\n")
    
    # Rating category insights
    insights.append("### Rating Categories")
    for category in category_summary.index:
        insights.append(f"- {category}: {category_summary.loc[category, 'count']:,} titles ({category_summary.loc[category, 'percentage']:.1f}%)")
    
    target_audience = category_summary.loc['Adult/Mature', 'percentage']
    insights.append(f"\n**Target Audience Strategy**: {target_audience:.1f}% of content is rated for adult/mature audiences, suggesting this is the primary target demographic.\n")
    
    # Genre insights
    insights.append("\n## GENRE INSIGHTS\n")
    insights.append("### Top 5 Most Common Genres")
    for i in range(5):
        genre = genre_summary.index[i]
        count = genre_summary.iloc[i]['count']
        pct = genre_summary.iloc[i]['percentage']
        insights.append(f"{i+1}. {genre}: {count:,} titles ({pct:.1f}%)")
    
    insights.append(f"\n**Genre Strategy**: {genre_summary.index[0]} is the most prevalent genre, appearing in {genre_summary.iloc[0]['count']:,} titles.\n")
    
    # Type-specific insights
    insights.append("\n## CONTENT TYPE COMPARISONS\n")
    for rating in rating_type_crosstab.index[:5]:
        movie_pct = rating_type_crosstab.loc[rating, 'Movie']
        tv_pct = rating_type_crosstab.loc[rating, 'TV Show']
        if not pd.isna(movie_pct) and not pd.isna(tv_pct):
            insights.append(f"- {rating}: {movie_pct:.1f}% Movies, {tv_pct:.1f}% TV Shows")
    
    # Recommendations
    insights.append("\n## RECOMMENDATIONS\n")
    insights.append("1. **Target Audience Expansion**: With adult content dominating (TV-MA + R = {:.1f}%), consider investing in more family-friendly content (G, PG, TV-Y) to broaden the audience base.".format(
        (df[df['rating'].isin(['TV-MA', 'R'])].shape[0] / len(df)) * 100
    ))
    insights.append("2. **Genre Diversification**: While '{:s}' is dominant, exploring emerging genres could capture new audience segments.".format(genre_summary.index[0]))
    insights.append("3. **Content Type Optimization**: Ratings like 'PG-13' and 'TV-14' work well for both Movies and TV Shows - these are sweet spots for cross-type content investment.")
    insights.append("4. **Decade Strategy**: Analyze the heatmap to identify which rating categories are trending in recent years vs historical content.")
    
    # Save insights
    report_path = REPORTS_DIR / "task5_rating_genre_insights.md"
    with open(report_path, 'w') as f:
        f.write('\n'.join(insights))
    
    print(f"\nInsights report saved to: {report_path}")
    
    # Print summary to console
    print("\nKEY FINDINGS")
    print("-" * 50)
    print(f"Most common rating: {rating_summary.index[0]} ({rating_summary.iloc[0]['count']:,} titles)")
    print(f"Most common genre: {genre_summary.index[0]} ({genre_summary.iloc[0]['count']:,} titles)")
    print(f"Average genres per title: {df['genre_count'].mean():.2f}")
    print(f"Adult/Mature content: {category_summary.loc['Adult/Mature', 'count']:,} titles ({category_summary.loc['Adult/Mature', 'percentage']:.1f}%)")
    print(f"Family content: {category_summary.loc['Children/Family', 'count']:,} titles ({category_summary.loc['Children/Family', 'percentage']:.1f}%)")

def main():
    """Main execution function."""
    df = load_data()
    
    # Step 1: Rating distribution
    df, rating_summary, category_summary = analyze_rating_distribution(df)
    
    # Step 2: Genre distribution
    df, genre_summary = analyze_genre_distribution(df)
    
    # Step 3: Ratings by content type
    rating_type_crosstab, rating_type_counts = compare_ratings_by_type(df)
    
    # Step 4: Visualizations
    create_visualizations(df, rating_summary, genre_summary, category_summary)
    
    # Step 5: Insights
    generate_insights(df, rating_summary, genre_summary, category_summary, 
                     rating_type_crosstab, rating_type_counts)
    
    print("\n" + "=" * 70)
    print("TASK 5 COMPLETE! All outputs generated.")
    print("=" * 70)

if __name__ == "__main__":
    main()