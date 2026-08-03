"""
Netflix Data Cleaning & Preparation
=====================================
Task 1 of the Netflix Data Analytics Project.

This script loads the raw Netflix dataset, explores its structure,
cleans missing values / duplicates / formatting issues, and exports
an analysis-ready dataset to data/cleaned/.

Run from the project root:
    python scripts/data_cleaning.py
"""

from pathlib import Path

import pandas as pd

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------
PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DATA_PATH = PROJECT_ROOT / "data" / "raw" / "netflix_raw.csv"
CLEANED_DATA_PATH = PROJECT_ROOT / "data" / "cleaned" / "netflix_cleaned.csv"


# ---------------------------------------------------------------------------
# Step 1: Import Dataset
# ---------------------------------------------------------------------------
def load_dataset(path: Path) -> pd.DataFrame:
    """
    Load the Netflix dataset from a CSV file and print a quick sanity check.

    Args:
        path: Path to the raw CSV file.

    Returns:
        The loaded DataFrame.

    Raises:
        FileNotFoundError: If the file does not exist at `path`.
    """
    if not path.exists():
        raise FileNotFoundError(
            f"Dataset not found at {path}. "
            "Confirm the file has been placed in data/raw/."
        )

    df = pd.read_csv(path, encoding="utf-8")

    print("=" * 70)
    print("STEP 1: DATASET IMPORT")
    print("=" * 70)
    print(f"Loaded file : {path}")
    print(f"Dimensions  : {df.shape[0]} rows x {df.shape[1]} columns")

    print("\n--- First 5 records ---")
    print(df.head())

    print("\n--- Last 5 records ---")
    print(df.tail())

    return df


# ---------------------------------------------------------------------------
# Step 2: Explore the Dataset
# ---------------------------------------------------------------------------
def explore_dataset(df: pd.DataFrame) -> None:
    """
    Print a full diagnostic profile of the dataset: dtypes, summary stats,
    missing values (including disguised placeholders), duplicates, and
    unique values in key categorical columns.

    Args:
        df: The DataFrame to explore.
    """
    print("\n" + "=" * 70)
    print("STEP 2: DATASET EXPLORATION")
    print("=" * 70)

    print("\n--- Column names ---")
    print(df.columns.tolist())

    print("\n--- Data types ---")
    print(df.dtypes)

    print("\n--- Summary statistics (all columns) ---")
    print(df.describe(include="all"))

    print("\n--- Missing values (standard NaN) ---")
    print(df.isnull().sum())

    # This dataset disguises missing values as the literal string
    # "Not Given" rather than true NaN, so we check for that separately.
    print("\n--- Disguised missing values ('Not Given' placeholder) ---")
    placeholder_counts = (df == "Not Given").sum()
    print(placeholder_counts[placeholder_counts > 0])

    print("\n--- Exact duplicate rows (all columns identical) ---")
    print(f"Count: {df.duplicated().sum()}")

    print("\n--- Likely duplicate records (same title/type/director) ---")
    dup_subset = df.duplicated(subset=["title", "type", "director"], keep=False)
    print(f"Count: {df.duplicated(subset=['title', 'type', 'director']).sum()}")
    if dup_subset.sum() > 0:
        print(df.loc[dup_subset, ["show_id", "title", "type", "director", "country"]])

    print("\n--- Unique values: type ---")
    print(df["type"].value_counts())

    print("\n--- Unique values: rating ---")
    print(df["rating"].value_counts())

    print(f"\n--- Unique countries: {df['country'].nunique()} ---")
    print(f"--- Unique directors: {df['director'].nunique()} ---")
    print(f"--- release_year range: {df['release_year'].min()} - {df['release_year'].max()} ---")


# ---------------------------------------------------------------------------
# Step 3: Handle Missing Values
# ---------------------------------------------------------------------------
def handle_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    """
    Replace disguised missing-value placeholders ("Not Given") with an
    explicit "Unknown" label in the `director` and `country` columns.

    We keep these as an explicit category rather than dropping rows,
    since director is missing for ~29% of records and country for ~3%;
    dropping either would discard a large, non-random slice of the data.

    Args:
        df: The DataFrame to clean.

    Returns:
        A new DataFrame with missing values handled.
    """
    print("\n" + "=" * 70)
    print("STEP 3: HANDLE MISSING VALUES")
    print("=" * 70)

    df = df.copy()
    placeholder_cols = ["director", "country"]

    print("\n--- Before ---")
    for col in placeholder_cols:
        print(f"{col}: {(df[col] == 'Not Given').sum()} placeholder values")

    for col in placeholder_cols:
        df[col] = df[col].replace("Not Given", "Unknown")

    print("\n--- After ---")
    for col in placeholder_cols:
        print(f"{col}: {(df[col] == 'Not Given').sum()} placeholder values remaining, "
              f"{(df[col] == 'Unknown').sum()} now labeled 'Unknown'")

    return df


# ---------------------------------------------------------------------------
# Step 4: Remove Duplicates
# ---------------------------------------------------------------------------
def remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    """
    Detect and remove duplicate records based on title/type/director,
    keeping the first occurrence.

    Args:
        df: The DataFrame to de-duplicate.

    Returns:
        A new DataFrame with duplicates removed.
    """
    print("\n" + "=" * 70)
    print("STEP 4: REMOVE DUPLICATES")
    print("=" * 70)

    subset = ["title", "type", "director"]
    before_count = len(df)
    duplicate_count = df.duplicated(subset=subset).sum()

    print(f"\nRecords before removal : {before_count}")
    print(f"Duplicate records found: {duplicate_count}")

    df = df.drop_duplicates(subset=subset, keep="first").reset_index(drop=True)

    print(f"Records after removal  : {len(df)}")

    return df


# ---------------------------------------------------------------------------
# Step 5: Clean Formatting Issues
# ---------------------------------------------------------------------------
def clean_formatting(df: pd.DataFrame) -> pd.DataFrame:
    """
    Strip leading/trailing whitespace from all text columns and convert
    `date_added` to a proper datetime dtype.

    Note: This dataset has no casing inconsistencies in `country`, `rating`,
    or `type` (verified during exploration), so no case-normalization is
    applied beyond whitespace stripping.

    Args:
        df: The DataFrame to clean.

    Returns:
        A new DataFrame with formatting issues resolved.
    """
    print("\n" + "=" * 70)
    print("STEP 5: CLEAN FORMATTING ISSUES")
    print("=" * 70)

    df = df.copy()

    # Strip whitespace from every text column. Using dtype.kind == "O" instead
    # of select_dtypes(include="object") avoids a FutureWarning on newer
    # pandas versions that use a dedicated "string" backend.
    text_cols = [col for col in df.columns if df[col].dtype.kind == "O"]
    whitespace_fixed = 0
    for col in text_cols:
        original = df[col].astype(str)
        stripped = original.str.strip()
        whitespace_fixed += (original != stripped).sum()
        df[col] = stripped
    print(f"\nWhitespace trimmed on {whitespace_fixed} cell(s) across {len(text_cols)} text columns.")

    # Convert date_added to datetime
    before_dtype = df["date_added"].dtype
    df["date_added"] = pd.to_datetime(df["date_added"], format="%m/%d/%Y", errors="coerce")
    unparseable = df["date_added"].isna().sum()
    print(f"date_added converted: {before_dtype} -> {df['date_added'].dtype} "
          f"({unparseable} unparseable value(s))")

    return df


# ---------------------------------------------------------------------------
# Step 6: Standardize Columns
# ---------------------------------------------------------------------------
def standardize_columns(df: pd.DataFrame) -> pd.DataFrame:
    """
    Standardize dtypes and derive convenience columns needed by later tasks:
      - `type`: cast to categorical (Movie / TV Show).
      - `rating`: cast to categorical (already clean, 14 known values).
      - `country`: cast to categorical.
      - `date_added`: derive `date_added_year` and `date_added_month`
        (Int64, nullable) for the Task 4 time-series analysis.

    Args:
        df: The DataFrame to standardize.

    Returns:
        A new DataFrame with standardized columns.
    """
    print("\n" + "=" * 70)
    print("STEP 6: STANDARDIZE COLUMNS")
    print("=" * 70)

    df = df.copy()

    df["type"] = df["type"].astype("category")
    df["country"] = df["country"].astype("category")
    df["rating"] = df["rating"].astype("category")
    print(f"\ntype     -> category ({df['type'].nunique()} levels)")
    print(f"country  -> category ({df['country'].nunique()} levels)")
    print(f"rating   -> category ({df['rating'].nunique()} levels)")

    # Nullable integer dtype ("Int64") since a handful of date_added rows
    # could in principle be missing/unparseable in future data refreshes.
    df["date_added_year"] = df["date_added"].dt.year.astype("Int64")
    df["date_added_month"] = df["date_added"].dt.month.astype("Int64")
    print("date_added_year / date_added_month derived from date_added.")

    return df


# ---------------------------------------------------------------------------
# Step 7: Validate Data Quality
# ---------------------------------------------------------------------------
def validate_dataset(df_before: pd.DataFrame, df_after: pd.DataFrame) -> None:
    """
    Run final validation checks on the cleaned dataset and print a
    before-vs-after comparison summary.

    Args:
        df_before: The original, unmodified DataFrame (post Step 1 load).
        df_after: The fully cleaned DataFrame.
    """
    print("\n" + "=" * 70)
    print("STEP 7: VALIDATE DATA QUALITY")
    print("=" * 70)

    print("\n--- Before vs After ---")
    print(f"{'Metric':<35}{'Before':>15}{'After':>15}")
    print("-" * 65)
    print(f"{'Rows':<35}{len(df_before):>15}{len(df_after):>15}")
    print(f"{'Columns':<35}{df_before.shape[1]:>15}{df_after.shape[1]:>15}")
    print(f"{'Duplicate records':<35}"
          f"{df_before.duplicated(subset=['title', 'type', 'director']).sum():>15}"
          f"{df_after.duplicated(subset=['title', 'type', 'director']).sum():>15}")
    placeholder_label = "\"Not Given\" placeholders"
    print(f"{placeholder_label:<35}"
      f"{(df_before == 'Not Given').sum().sum():>15}"
      f"{(df_after == 'Not Given').sum().sum():>15}")
    print(f"{'date_added dtype':<35}"
          f"{str(df_before['date_added'].dtype):>15}"
          f"{str(df_after['date_added'].dtype):>15}")

    print("\n--- Final validation checks ---")
    checks_passed = True

    no_missing = df_after.isnull().sum().drop(
        labels=["date_added_year", "date_added_month"], errors="ignore"
    ).eq(0).all()
    print(f"[{'PASS' if no_missing else 'FAIL'}] No unexpected missing values in core columns")
    checks_passed &= no_missing

    no_dupes = df_after.duplicated(subset=["title", "type", "director"]).sum() == 0
    print(f"[{'PASS' if no_dupes else 'FAIL'}] No duplicate records remain")
    checks_passed &= no_dupes

    no_placeholders = (df_after == "Not Given").sum().sum() == 0
    print(f"[{'PASS' if no_placeholders else 'FAIL'}] No 'Not Given' placeholders remain")
    checks_passed &= no_placeholders

    date_is_datetime = pd.api.types.is_datetime64_any_dtype(df_after["date_added"])
    print(f"[{'PASS' if date_is_datetime else 'FAIL'}] date_added is a proper datetime dtype")
    checks_passed &= date_is_datetime

    print(f"\nOverall: {'ALL CHECKS PASSED' if checks_passed else 'SOME CHECKS FAILED - review above'}")

    if not checks_passed:
        raise ValueError("Data validation failed. See failed checks above before exporting.")


# ---------------------------------------------------------------------------
# Step 8: Export Dataset
# ---------------------------------------------------------------------------
def export_dataset(df: pd.DataFrame, path: Path) -> None:
    """
    Export the cleaned dataset to CSV.

    Args:
        df: The cleaned DataFrame to export.
        path: Destination path for the cleaned CSV.
    """
    print("\n" + "=" * 70)
    print("STEP 8: EXPORT DATASET")
    print("=" * 70)

    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)

    print(f"\nCleaned dataset exported to: {path}")
    print(f"Final dimensions: {df.shape[0]} rows x {df.shape[1]} columns")


def main() -> None:
    df_raw = load_dataset(RAW_DATA_PATH)
    explore_dataset(df_raw)
    df = handle_missing_values(df_raw)
    df = clean_formatting(df)      # whitespace must be normalized BEFORE dedup,
    df = remove_duplicates(df)     # or whitespace-only dupes slip through.
    df = standardize_columns(df)
    validate_dataset(df_before=df_raw, df_after=df)
    export_dataset(df, CLEANED_DATA_PATH)
    print("\nTask 1 (Netflix Data Cleaning & Preparation) complete.")


if __name__ == "__main__":
    main()