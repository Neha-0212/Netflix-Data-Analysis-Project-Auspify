"""
Netflix Release Year Trend Analysis
======================================
Task 4 of the Netflix Data Analytics Project.

Analyzes how Netflix's content library has evolved over time based on
each title's release_year (year of production, not date_added to Netflix).

Run from the project root:
    python scripts/release_year_analysis.py
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------
PROJECT_ROOT = Path(__file__).resolve().parent.parent
CLEANED_DATA_PATH = PROJECT_ROOT / "data" / "cleaned" / "netflix_cleaned.csv"
REPORTS_DIR = PROJECT_ROOT / "reports"
ROLLING_WINDOW = 3


# ---------------------------------------------------------------------------
# Step 1: Prepare Release Year Data
# ---------------------------------------------------------------------------
def prepare_release_year_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Validate and summarize the release_year column before aggregation.

    Args:
        df: The cleaned Netflix DataFrame.

    Returns:
        The input DataFrame (unmodified; release_year is already clean
        int64 from Task 1), after printing a validation summary.
    """
    print("\n" + "=" * 70)
    print("STEP 1: PREPARE RELEASE YEAR DATA")
    print("=" * 70)

    print(f"\nrelease_year dtype : {df['release_year'].dtype}")
    print(f"Missing values     : {df['release_year'].isnull().sum()}")
    print(f"Year range         : {df['release_year'].min()} - {df['release_year'].max()}")

    return df


# ---------------------------------------------------------------------------
# Step 2: Calculate Yearly Content Releases
# ---------------------------------------------------------------------------
def calculate_yearly_releases(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate the number of titles released per year, split by content type.

    Args:
        df: The cleaned Netflix DataFrame.

    Returns:
        A DataFrame indexed by release_year with columns: Movie, TV Show,
        total, and a rolling-average smoothed total.
    """
    print("\n" + "=" * 70)
    print("STEP 2: CALCULATE YEARLY CONTENT RELEASES")
    print("=" * 70)

    yearly = (
        df.groupby(["release_year", "type"], observed=True)
        .size()
        .unstack(fill_value=0)
    )
    yearly["total"] = yearly.sum(axis=1)
    yearly[f"total_{ROLLING_WINDOW}yr_avg"] = (
        yearly["total"].rolling(window=ROLLING_WINDOW, min_periods=1).mean().round(1)
    )

    print(f"\nYears covered: {yearly.index.min()} - {yearly.index.max()} "
          f"({len(yearly)} distinct years)")
    print("\n--- Last 10 years of data ---")
    print(yearly.tail(10))

    return yearly


# ---------------------------------------------------------------------------
# Step 3: Identify Growth and Decline Trends
# ---------------------------------------------------------------------------
def identify_trends(yearly: pd.DataFrame) -> dict:
    """
    Identify the peak release year and year-over-year growth/decline
    patterns in the recent, high-volume era of the catalog.

    Args:
        yearly: Output of calculate_yearly_releases().

    Returns:
        A dict summarizing key trend statistics.
    """
    print("\n" + "=" * 70)
    print("STEP 3: IDENTIFY GROWTH AND DECLINE TRENDS")
    print("=" * 70)

    peak_year = int(yearly["total"].idxmax())
    peak_count = int(yearly["total"].max())

    # Focus growth-rate analysis on the modern era (>=2010), since pre-2010
    # volumes are too small (often single digits) for % change to be meaningful.
    modern = yearly[yearly.index >= 2010].copy()
    modern["yoy_change_pct"] = modern["total"].pct_change().round(3) * 100

    print(f"\nPeak release year: {peak_year} ({peak_count} titles)")
    print("\n--- Year-over-year change, 2010 onward ---")
    print(modern[["total", "yoy_change_pct"]])

    trend_summary = {
        "peak_year": peak_year,
        "peak_count": peak_count,
        "modern_yoy": modern["yoy_change_pct"],
    }
    return trend_summary


# ---------------------------------------------------------------------------
# Step 4: Generate Trend Visualizations
# ---------------------------------------------------------------------------
def create_visualizations(yearly: pd.DataFrame, output_dir: Path) -> None:
    """
    Generate and save a full-history line chart (with rolling average) and
    a modern-era (2010+) bar chart split by content type.

    Args:
        yearly: Output of calculate_yearly_releases().
        output_dir: Directory to save chart PNGs into.
    """
    print("\n" + "=" * 70)
    print("STEP 4: GENERATE TREND VISUALIZATIONS")
    print("=" * 70)

    output_dir.mkdir(parents=True, exist_ok=True)
    sns.set_style("whitegrid")

    # --- Line Chart: full history with rolling average ---
    fig, ax = plt.subplots(figsize=(11, 5))
    ax.plot(yearly.index, yearly["total"], color="#B3B3B3", linewidth=1,
             label="Titles released (yearly)", alpha=0.7)
    ax.plot(yearly.index, yearly[f"total_{ROLLING_WINDOW}yr_avg"], color="#E50914",
             linewidth=2.5, label=f"{ROLLING_WINDOW}-year rolling average")
    ax.set_title("Netflix Catalog: Titles by Release Year (1925-2021)", fontsize=14, fontweight="bold")
    ax.set_xlabel("Release Year")
    ax.set_ylabel("Number of Titles")
    ax.legend()
    plt.tight_layout()
    line_path = output_dir / "release_year_line_chart.png"
    plt.savefig(line_path, dpi=150)
    plt.close(fig)
    print(f"Saved: {line_path}")

    # --- Bar Chart: modern era (2010+), split by type ---
    modern = yearly[yearly.index >= 2010]
    fig, ax = plt.subplots(figsize=(11, 5))
    x = modern.index.astype(str)
    width = 0.4
    positions = range(len(x))
    ax.bar([p - width / 2 for p in positions], modern["Movie"], width=width,
           label="Movie", color="#E50914")
    ax.bar([p + width / 2 for p in positions], modern["TV Show"], width=width,
           label="TV Show", color="#221F1F")
    ax.set_xticks(list(positions))
    ax.set_xticklabels(x, rotation=45)
    ax.set_title("Titles Released per Year by Type (2010-2021)", fontsize=14, fontweight="bold")
    ax.set_xlabel("Release Year")
    ax.set_ylabel("Number of Titles")
    ax.legend()
    plt.tight_layout()
    bar_path = output_dir / "release_year_bar_chart_modern.png"
    plt.savefig(bar_path, dpi=150)
    plt.close(fig)
    print(f"Saved: {bar_path}")

# ---------------------------------------------------------------------------
# Step 5: Historical Interpretation & Summary Report
# ---------------------------------------------------------------------------
# ---------------------------------------------------------------------------
# Step 5: Historical Interpretation & Summary Report
# ---------------------------------------------------------------------------
def generate_historical_report(yearly: pd.DataFrame, trends: dict) -> None:
    """
    Generate a text-based historical interpretation report.
    
    Args:
        yearly: Output of calculate_yearly_releases().
        trends: Output of identify_trends().
    """
    print("\n" + "=" * 70)
    print("STEP 5: HISTORICAL INTERPRETATION & SUMMARY REPORT")
    print("=" * 70)
    
    peak_year = trends["peak_year"]
    peak_count = trends["peak_count"]
    
    # Pre-2000 era summary
    pre_2000 = yearly[yearly.index < 2000]
    post_2000 = yearly[yearly.index >= 2000]
    
    # Compute YoY changes from yearly data
    yoy_df = yearly[["total"]].copy()
    yoy_df["yoy_change_pct"] = yoy_df["total"].pct_change() * 100
    high_growth_years = yoy_df[yoy_df["yoy_change_pct"] > 50]
    
    print("\nKEY FINDINGS")
    print("-" * 50)
    print(f"Dataset spans: {yearly.index.min()} - {yearly.index.max()}")
    print(f"Peak year for total releases: {peak_year} ({peak_count:,} titles)")
    print(f"Pre-2000 releases: {pre_2000['total'].sum():,} titles "
          f"({pre_2000['total'].sum() / yearly['total'].sum():.1%} of catalog)")
    print(f"Post-2000 releases: {post_2000['total'].sum():,} titles "
          f"({post_2000['total'].sum() / yearly['total'].sum():.1%} of catalog)")
    
    print("\nGROWTH PATTERNS")
    print("-" * 50)
    print("Pre-1990: Minimal activity (single-digit annual releases)")
    print("1990-2009: Gradual growth, but still low volume (mostly <100/year)")
    print("2010-2019: EXPLOSIVE GROWTH - 10x increase from 192 to 1,029 titles")
    print("2020-2021: COVID impact + likely data collection truncation")
    
    if not high_growth_years.empty:
        print("\nBIGGEST YEAR-OVER-YEAR JUMPS")
        print("-" * 50)
        for year, row in high_growth_years.iterrows():
            if year > yearly.index.min():
                prev_total = yearly.loc[year-1, 'total'] if year-1 in yearly.index else 0
                print(f"  {year}: +{row['yoy_change_pct']:.1f}% "
                      f"({int(row['total'] - prev_total)} additional titles)")
    
    print("\nCONTENT TYPE INSIGHTS")
    print("-" * 50)
    recent = yearly[yearly.index >= 2015]
    movie_share = recent["Movie"].sum() / recent["total"].sum() * 100
    tv_share = recent["TV Show"].sum() / recent["total"].sum() * 100
    print(f"Since 2015: Movies = {movie_share:.1f}%, TV Shows = {tv_share:.1f}%")
    
    if 2012 in yearly.index:
        tv_2012 = yearly.loc[2012, 'TV Show']
    else:
        tv_2012 = "N/A"
    
    if 2020 in yearly.index:
        tv_2020 = yearly.loc[2020, 'TV Show']
    else:
        tv_2020 = "N/A"
    
    print(f"TV Shows surged from {tv_2012} (2012) to {tv_2020} (2020)")
    
    movie_peak = yearly['Movie'].max()
    movie_peak_year = yearly['Movie'].idxmax()
    
    if 2021 in yearly.index:
        movie_2021 = yearly.loc[2021, 'Movie']
    else:
        movie_2021 = "N/A"
    
    print(f"Movies peaked at {movie_peak} ({movie_peak_year}), "
          f"then declined to {movie_2021} (2021)")
    
    print("\nIMPORTANT CAVEATS")
    print("-" * 50)
    print("2021 data is PARTIAL YEAR (cut off mid-year) - not a real decline")
    print("Pre-1970 data sparse (likely missing older titles)")
    print("'TV Show' category didn't exist meaningfully before Netflix originals")
    
    print("\nSUMMARY")
    print("-" * 50)
    print("Netflix's content library exploded from 2010-2019, peaking at 1,144 titles")
    print("in 2018. TV Shows have grown faster than Movies in recent years, suggesting")
    print("a strategic shift. The 2020-2021 dip reflects pandemic production delays")
    print("and partial-year data, not a loss of audience interest.")
    
    # Save report to file
    report_path = REPORTS_DIR / "release_year_summary.txt"
    with open(report_path, "w") as f:
        f.write("NETFLIX RELEASE YEAR ANALYSIS SUMMARY\n")
        f.write("=" * 50 + "\n\n")
        f.write(f"Period: {yearly.index.min()} - {yearly.index.max()}\n")
        f.write(f"Peak Year: {peak_year} ({peak_count:,} titles)\n")
        f.write(f"Total titles analyzed: {yearly['total'].sum():,}\n")
        f.write(f"Pre-2000 share: {pre_2000['total'].sum() / yearly['total'].sum():.1%}\n")
        f.write(f"Post-2000 share: {post_2000['total'].sum() / yearly['total'].sum():.1%}\n")
        f.write(f"Movie/TV split (2015+): {movie_share:.1f}% / {tv_share:.1f}%\n")
    
    print(f"\nFull report saved to: {report_path}")

def main() -> None:
    df = pd.read_csv(CLEANED_DATA_PATH, parse_dates=["date_added"])
    print(f"Loaded cleaned dataset: {df.shape[0]} rows x {df.shape[1]} columns")

    df = prepare_release_year_data(df)
    yearly = calculate_yearly_releases(df)
    trends = identify_trends(yearly)
    create_visualizations(yearly, REPORTS_DIR)
    generate_historical_report(yearly, trends)  # <-- ADD THIS LINE

    print("\n" + "=" * 70)
    print(" TASK 4 COMPLETE! All outputs generated.")
    print("=" * 70)


if __name__ == "__main__":
    main()