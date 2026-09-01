import pandas as pd


# ==========================================
# LOAD SCRAPED DATA
# ==========================================

df = pd.read_csv("football_matches_2025_26.csv")

print("Original dataset:")
print(df.head())

print("\nOriginal shape:")
print(df.shape)


# ==========================================
# 1. CHECK MISSING VALUES
# ==========================================

print("\nMissing values BEFORE cleaning:")
print(df.isnull().sum())


# ==========================================
# 2. REMOVE DUPLICATE ROWS
# ==========================================

df = df.drop_duplicates()

print("\nAfter removing duplicates:")
print(df.shape)


# ==========================================
# 3. CLEAN TEXT COLUMNS
# ==========================================

text_columns = [
    "competition",
    "season",
    "home_team",
    "away_team"
]

for column in text_columns:

    df[column] = (
        df[column]
        .astype(str)
        .str.strip()
        .str.replace(r"\s+", " ", regex=True)
    )


# ==========================================
# 4. CLEAN DATE
# ==========================================

df["date"] = pd.to_datetime(
    df["date"],
    format="%Y%m%d",
    errors="coerce"
)


# ==========================================
# 5. CONVERT SCORES TO NUMERIC
# ==========================================

df["home_score"] = pd.to_numeric(
    df["home_score"],
    errors="coerce"
)

df["away_score"] = pd.to_numeric(
    df["away_score"],
    errors="coerce"
)


# ==========================================
# 6. REMOVE ROWS WITH MISSING IMPORTANT DATA
# ==========================================

df = df.dropna(
    subset=[
        "date",
        "competition",
        "home_team",
        "away_team",
        "home_score",
        "away_score"
    ]
)


# ==========================================
# 7. CONVERT SCORES TO INTEGER
# ==========================================

df["home_score"] = df["home_score"].astype(int)
df["away_score"] = df["away_score"].astype(int)


# ==========================================
# 8. REMOVE INVALID SCORES
# ==========================================

df = df[
    (df["home_score"] >= 0) &
    (df["away_score"] >= 0)
]


# ==========================================
# 9. REMOVE INVALID MATCHES
# ==========================================

df = df[
    df["home_team"] != df["away_team"]
]


# ==========================================
# 10. REMOVE DUPLICATE MATCHES
# ==========================================

df = df.drop_duplicates(
    subset=[
        "date",
        "competition",
        "home_team",
        "away_team"
    ]
)


# ==========================================
# 11. SORT DATA
# ==========================================

df = df.sort_values(
    by=["date", "competition"]
).reset_index(drop=True)


# ==========================================
# 12. FORMAT DATE
# ==========================================

df["date"] = df["date"].dt.strftime("%Y-%m-%d")


# ==========================================
# FINAL DATA CHECK
# ==========================================

print("\n================================")
print("DATA CLEANING COMPLETE")
print("================================")

print("\nFinal shape:")
print(df.shape)

print("\nMissing values AFTER cleaning:")
print(df.isnull().sum())

print("\nDuplicate rows AFTER cleaning:")
print(df.duplicated().sum())

print("\nCleaned dataset:")
print(df.head(10))


# ==========================================
# SAVE CLEAN DATASET
# ==========================================

df.to_csv(
    "football_matches_2025_26_clean.csv",
    index=False
)

print("\nClean dataset saved:")
print("football_matches_2025_26_clean.csv")