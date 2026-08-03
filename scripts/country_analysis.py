"""
Netflix Country-Wise Content Analysis
========================================
Task 3 of the Netflix Data Analytics Project.

Analyzes Netflix content distribution across countries and identifies
leading content-producing nations.

Run from the project root:
    python scripts/country_analysis.py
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
UNKNOWN_LABEL = "Unknown"
TOP_N = 10


# ---------------------------------------------------------------------------
# Step 1: Extract and Normalize Country Information
# ---------------------------------------------------------------------------
def normalize_countries(df: pd.DataFrame) -> pd.DataFrame:
    """
    Explode the `country` column into one row per (title, country) pair,
    handling comma-separated multi-country entries defensively (this
    dataset currently has none, but the logic generalizes if that changes),
    and excluding the "Unknown" placeholder from country-level analysis.

    Args:
        df: The cleaned Netflix DataFrame.

    Returns:
        A long-format DataFrame with one row per (show_id, country) pair,
        excluding "Unknown" countries.
    """
    print("\n" + "=" * 70)
    print("STEP 1: EXTRACT AND NORMALIZE COUNTRY INFORMATION")
    print("=" * 70)

    countries_split = df["country"].astype(str).str.split(",")
    multi_country_titles = (countries_split.str.len() > 1).sum()
    print(f"\nTitles with multiple listed countries: {multi_country_titles}")

    exploded = df.assign(country=countries_split).explode("country")
    exploded["country"] = exploded["country"].str.strip()

    unknown_count = (exploded["country"] == UNKNOWN_LABEL).sum()
    exploded = exploded[exploded["country"] != UNKNOWN_LABEL].copy()

    print(f"Rows excluded as '{UNKNOWN_LABEL}': {unknown_count}")
    print(f"Rows remaining for country analysis: {len(exploded)}")
    print(f"Unique countries represented: {exploded['country'].nunique()}")

    return exploded


# ---------------------------------------------------------------------------
# Step 2-3: Aggregate and Rank Countries
# ---------------------------------------------------------------------------
def rank_countries(exploded_df: pd.DataFrame, top_n: int = TOP_N) -> pd.DataFrame:
    """
    Aggregate title counts by country and rank them.

    Note: a title with multiple countries is counted once per country it
    lists, so totals across countries will exceed total unique titles.

    Args:
        exploded_df: Output of normalize_countries().
        top_n: Number of top countries to return.

    Returns:
        A ranked DataFrame with columns: rank, country, title_count.
    """
    print("\n" + "=" * 70)
    print(f"STEP 2-3: AGGREGATE AND RANK COUNTRIES (Top {top_n})")
    print("=" * 70)

    counts = (
        exploded_df.groupby("country", observed=True)["show_id"]
        .nunique()
        .sort_values(ascending=False)
        .reset_index(name="title_count")
    )
    counts.insert(0, "rank", range(1, len(counts) + 1))

    top_countries = counts.head(top_n)
    print(f"\n{'Rank':<6}{'Country':<25}{'Titles':>10}")
    print("-" * 41)
    for _, row in top_countries.iterrows():
        print(f"{row['rank']:<6}{row['country']:<25}{row['title_count']:>10}")

    return counts


# ---------------------------------------------------------------------------
# Step 5: Generate Visualizations
# ---------------------------------------------------------------------------
def create_visualizations(country_ranks: pd.DataFrame, output_dir: Path, top_n: int = TOP_N) -> None:
    """
    Generate and save a horizontal bar chart of the top N countries and a
    distribution chart showing the broader spread of country contributions.

    Args:
        country_ranks: Output of rank_countries() (full ranked list).
        output_dir: Directory to save chart PNGs into.
        top_n: Number of top countries to highlight.
    """
    print("\n" + "=" * 70)
    print("STEP 5: GENERATE VISUALIZATIONS")
    print("=" * 70)

    output_dir.mkdir(parents=True, exist_ok=True)
    sns.set_style("whitegrid")

    # --- Horizontal Bar Chart: Top N Countries ---
    top = country_ranks.head(top_n).sort_values("title_count")  # ascending for barh
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.barh(top["country"], top["title_count"], color="#E50914")
    ax.set_title(f"Top {top_n} Countries by Netflix Title Count", fontsize=14, fontweight="bold")
    ax.set_xlabel("Number of Titles")
    ax.set_ylabel("Country")
    for i, (country, count) in enumerate(zip(top["country"], top["title_count"])):
        ax.text(count + 20, i, str(count), va="center", fontsize=9)
    plt.tight_layout()
    top10_path = output_dir / "country_top10_bar_chart.png"
    plt.savefig(top10_path, dpi=150)
    plt.close(fig)
    print(f"Saved: {top10_path}")

    # --- Distribution Analysis: how concentrated is content among countries ---
    total_titles = country_ranks["title_count"].sum()
    country_ranks_sorted = country_ranks.sort_values("title_count", ascending=False).reset_index(drop=True)
    country_ranks_sorted["cumulative_pct"] = (
        country_ranks_sorted["title_count"].cumsum() / total_titles * 100
    )

    fig, ax = plt.subplots(figsize=(9, 5))
    ax.plot(range(1, len(country_ranks_sorted) + 1), country_ranks_sorted["cumulative_pct"],
            color="#221F1F", linewidth=2)
    ax.axhline(80, color="#E50914", linestyle="--", linewidth=1, label="80% threshold")
    ax.set_title("Content Concentration Across Countries (Cumulative %)", fontsize=14, fontweight="bold")
    ax.set_xlabel("Number of Countries (ranked by title count)")
    ax.set_ylabel("Cumulative % of Titles")
    ax.legend()
    plt.tight_layout()
    dist_path = output_dir / "country_distribution_concentration.png"
    plt.savefig(dist_path, dpi=150)
    plt.close(fig)
    print(f"Saved: {dist_path}")

    countries_for_80pct = (country_ranks_sorted["cumulative_pct"] <= 80).sum() + 1
    print(f"\n{countries_for_80pct} out of {len(country_ranks_sorted)} countries "
          f"account for ~80% of all titles.")


# ---------------------------------------------------------------------------
# Step 6: Generate Business Insights
# ---------------------------------------------------------------------------
def generate_insights_report(country_ranks: pd.DataFrame, output_dir: Path, top_n: int = TOP_N) -> str:
    """
    Interpret the country distribution and generate a business-insight
    summary, printed to console and saved as a markdown report.

    Args:
        country_ranks: Output of rank_countries() (full ranked list).
        output_dir: Directory to save the report into.
        top_n: Number of top countries referenced in the narrative.

    Returns:
        The generated report text.
    """
    print("\n" + "=" * 70)
    print("STEP 6: BUSINESS INSIGHTS")
    print("=" * 70)

    total_titles = country_ranks["title_count"].sum()
    top = country_ranks.head(top_n).copy()
    top["share_pct"] = (top["title_count"] / total_titles * 100).round(1)

    us_row = country_ranks[country_ranks["country"] == "United States"].iloc[0]
    us_share = round(us_row["title_count"] / total_titles * 100, 1)

    country_ranks_sorted = country_ranks.sort_values("title_count", ascending=False).reset_index(drop=True)
    country_ranks_sorted["cumulative_pct"] = (
        country_ranks_sorted["title_count"].cumsum() / total_titles * 100
    )
    countries_for_80pct = int((country_ranks_sorted["cumulative_pct"] <= 80).sum() + 1)
    total_countries = len(country_ranks)

    top_table = "\n".join(
        f"| {r['rank']} | {r['country']} | {r['title_count']} | {r['share_pct']}% |"
        for _, r in top.iterrows()
    )

    report = f"""# Netflix Country-Wise Content Analysis — Summary Report

## Top {top_n} Content-Producing Countries

| Rank | Country | Titles | Share of Analyzed Titles |
|---|---|---|---|
{top_table}

## Interpretation
The United States alone accounts for {us_share}% of all country-attributed
titles, reflecting Netflix's origins as a US-based platform with a deep
domestic content library. India and the United Kingdom follow as the next
largest markets, both former or current major English-language and
Bollywood-adjacent production hubs.

Content is highly concentrated: just {countries_for_80pct} of {total_countries}
countries ({round(countries_for_80pct / total_countries * 100)}%) account for
roughly 80% of all country-attributed titles. The long tail beyond the top
{top_n} contributes a comparatively small share individually, though
collectively these markets represent meaningful international reach.

## Business Insights
1. **US content dominance signals licensing/production legacy, not
   necessarily current strategy.** A high historical US share doesn't
   preclude Netflix from actively growing international originals -
   this dataset reflects catalog composition, not recent investment trends.
2. **India as the #2 market suggests strong regional strategy.** With over
   1,000 titles, India appears to be a priority market for content
   localization - worth further segmenting by genre/rating to understand
   whether this is licensed content, local originals, or both.
3. **Long-tail markets represent expansion opportunity.** With {total_countries}
   countries represented but content heavily concentrated in the top tier,
   there's room to assess whether underrepresented regions (by population
   or subscriber base) are being underserved relative to their market size.

*Note: Titles listed under "Unknown" country were excluded from this
analysis per project scope. Titles are counted once per listed country -
since no titles in this dataset list multiple countries, these totals
equal unique title counts ({int(total_titles)} titles across {total_countries}
known countries).*
"""

    print(report)

    output_dir.mkdir(parents=True, exist_ok=True)
    report_path = output_dir / "task3_country_insights.md"
    report_path.write_text(report, encoding="utf-8")
    print(f"\nReport saved to: {report_path}")

    return report


def main() -> None:
    df = pd.read_csv(CLEANED_DATA_PATH, parse_dates=["date_added"])
    print(f"Loaded cleaned dataset: {df.shape[0]} rows x {df.shape[1]} columns")

    exploded = normalize_countries(df)
    country_ranks = rank_countries(exploded, TOP_N)
    create_visualizations(country_ranks, REPORTS_DIR, TOP_N)
    generate_insights_report(country_ranks, REPORTS_DIR, TOP_N)

    print("\nTask 3 (Country-Wise Netflix Content Analysis) complete.")


if __name__ == "__main__":
    main()