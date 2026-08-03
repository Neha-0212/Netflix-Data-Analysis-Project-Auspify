"""
Netflix Content Type Analysis Dashboard
=========================================
Task 2 of the Netflix Data Analytics Project.

Analyzes and visualizes the distribution of Movies vs TV Shows in the
cleaned Netflix dataset.

Run from the project root:
    python scripts/content_type_analysis.py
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


# ---------------------------------------------------------------------------
# Step 1: Load Cleaned Dataset
# ---------------------------------------------------------------------------
def load_cleaned_dataset(path: Path) -> pd.DataFrame:
    """
    Load the cleaned Netflix dataset produced by Task 1.

    Args:
        path: Path to the cleaned CSV file.

    Returns:
        The loaded DataFrame.

    Raises:
        FileNotFoundError: If the cleaned dataset doesn't exist yet.
    """
    if not path.exists():
        raise FileNotFoundError(
            f"Cleaned dataset not found at {path}. "
            "Run scripts/data_cleaning.py (Task 1) first."
        )

    df = pd.read_csv(path, parse_dates=["date_added"])
    print(f"Loaded cleaned dataset: {df.shape[0]} rows x {df.shape[1]} columns")
    return df


# ---------------------------------------------------------------------------
# Step 2: Calculate Content Type Distribution
# ---------------------------------------------------------------------------
def calculate_content_type_distribution(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate total titles, per-type counts, and percentage distribution.

    Args:
        df: The cleaned Netflix DataFrame.

    Returns:
        A summary DataFrame with columns: type, count, percentage.
    """
    print("\n" + "=" * 70)
    print("STEP 2: CONTENT TYPE DISTRIBUTION")
    print("=" * 70)

    total_titles = len(df)
    counts = df["type"].value_counts()
    percentages = (counts / total_titles * 100).round(2)

    summary = pd.DataFrame({
        "type": counts.index,
        "count": counts.values,
        "percentage": percentages.values,
    })

    print(f"\nTotal titles : {total_titles}")
    for _, row in summary.iterrows():
        print(f"{row['type']:<10}: {row['count']:>5} titles ({row['percentage']}%)")

    return summary


# ---------------------------------------------------------------------------
# Step 3: Create Visualizations
# ---------------------------------------------------------------------------
def create_visualizations(df: pd.DataFrame, summary: pd.DataFrame, output_dir: Path) -> None:
    """
    Generate and save bar chart, pie chart, and count plot visualizations
    of the Movie vs TV Show distribution.

    Args:
        df: The cleaned Netflix DataFrame (used for the count plot).
        summary: Output of calculate_content_type_distribution().
        output_dir: Directory to save chart PNGs into.
    """
    print("\n" + "=" * 70)
    print("STEP 3: CREATE VISUALIZATIONS")
    print("=" * 70)

    output_dir.mkdir(parents=True, exist_ok=True)
    sns.set_style("whitegrid")
    palette = {"Movie": "#E50914", "TV Show": "#221F1F"}  # Netflix brand colors

    # --- Bar Chart ---
    fig, ax = plt.subplots(figsize=(7, 5))
    bars = ax.bar(summary["type"], summary["count"],
                   color=[palette[t] for t in summary["type"]])
    ax.set_title("Netflix Titles by Content Type", fontsize=14, fontweight="bold")
    ax.set_xlabel("Content Type")
    ax.set_ylabel("Number of Titles")
    for bar, count, pct in zip(bars, summary["count"], summary["percentage"]):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 50,
                 f"{count}\n({pct}%)", ha="center", fontsize=10)
    plt.tight_layout()
    bar_path = output_dir / "content_type_bar_chart.png"
    plt.savefig(bar_path, dpi=150)
    plt.close(fig)
    print(f"Saved: {bar_path}")

    # --- Pie Chart ---
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.pie(summary["count"], labels=summary["type"], autopct="%1.1f%%",
           colors=[palette[t] for t in summary["type"]], startangle=90,
           wedgeprops={"edgecolor": "white", "linewidth": 1.5})
    ax.set_title("Content Type Share", fontsize=14, fontweight="bold")
    plt.tight_layout()
    pie_path = output_dir / "content_type_pie_chart.png"
    plt.savefig(pie_path, dpi=150)
    plt.close(fig)
    print(f"Saved: {pie_path}")

    # --- Count Plot (Seaborn) ---
    fig, ax = plt.subplots(figsize=(7, 5))
    sns.countplot(data=df, x="type", hue="type", palette=palette, legend=False, ax=ax)
    ax.set_title("Content Type Count Plot", fontsize=14, fontweight="bold")
    ax.set_xlabel("Content Type")
    ax.set_ylabel("Count")
    plt.tight_layout()
    count_path = output_dir / "content_type_count_plot.png"
    plt.savefig(count_path, dpi=150)
    plt.close(fig)
    print(f"Saved: {count_path}")


# ---------------------------------------------------------------------------
# Step 4-5: Interpret Distribution & Summarize Business Insights
# ---------------------------------------------------------------------------
def generate_insights_report(summary: pd.DataFrame, output_dir: Path) -> str:
    """
    Interpret the content type distribution and generate a business-insight
    summary, printed to console and saved as a markdown report.

    Args:
        summary: Output of calculate_content_type_distribution().
        output_dir: Directory to save the report into.

    Returns:
        The generated report text.
    """
    print("\n" + "=" * 70)
    print("STEP 4-5: INTERPRETATION & BUSINESS INSIGHTS")
    print("=" * 70)

    movie_pct = summary.loc[summary["type"] == "Movie", "percentage"].iloc[0]
    tv_pct = summary.loc[summary["type"] == "TV Show", "percentage"].iloc[0]
    movie_count = int(summary.loc[summary["type"] == "Movie", "count"].iloc[0])
    tv_count = int(summary.loc[summary["type"] == "TV Show", "count"].iloc[0])
    ratio = round(movie_count / tv_count, 2)

    report = f"""# Netflix Content Type Analysis — Summary Report

## Distribution
- **Movies:** {movie_count} titles ({movie_pct}%)
- **TV Shows:** {tv_count} titles ({tv_pct}%)
- **Movie-to-TV Show ratio:** approximately {ratio}:1

## Interpretation
Movies make up roughly {round(movie_pct)}% of the Netflix catalog, more than
double the share of TV Shows. This reflects Netflix's historical catalog
strategy: movies are cheaper and faster to license or produce at scale
compared to multi-season TV content, which requires sustained production
investment and viewer retention across episodes/seasons.

## Business Insights
1. **Catalog strategy skews toward movies.** With a ~{ratio}:1 ratio, the
   platform's content acquisition has historically prioritized breadth of
   film titles over serialized content.
2. **TV Shows likely drive retention.** Industry data generally shows
   TV Shows correlate with higher watch-time and stickier engagement per
   title (multi-episode binge behavior), even though they're a smaller
   share of the catalog — suggesting a potential opportunity to grow TV
   Show investment for engagement, not just catalog size.
3. **Content strategy recommendation.** If the business goal is subscriber
   retention over subscriber acquisition, shifting incremental content
   budget toward original TV Shows may yield better ROI than adding more
   movie titles, given movies already dominate catalog share.

*Note: These are directional insights based on catalog composition alone;
validating the retention claim would require behavioral/viewership data,
which is out of scope for this dataset.*
"""

    print(report)

    output_dir.mkdir(parents=True, exist_ok=True)
    report_path = output_dir / "task2_content_type_insights.md"
    report_path.write_text(report, encoding="utf-8")
    print(f"\nReport saved to: {report_path}")

    return report


def main() -> None:
    df = load_cleaned_dataset(CLEANED_DATA_PATH)
    summary = calculate_content_type_distribution(df)
    create_visualizations(df, summary, REPORTS_DIR)
    generate_insights_report(summary, REPORTS_DIR)
    print("\nTask 2 (Content Type Analysis Dashboard) complete.")


if __name__ == "__main__":
    main()