import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
from datetime import date, timedelta


HEADERS = {
    "User-Agent": "Mozilla/5.0"
}


LEAGUES = {
    "Premier League": "eng.1",
    "La Liga": "esp.1",
    "Serie A": "ita.1",
    "Bundesliga": "ger.1",
    "Ligue 1": "fra.1",
    "Eredivisie": "ned.1",
    "Primeira Liga": "por.1",
    "Belgian Pro League": "bel.1",
    "Scottish Premiership": "sco.1"
}


def scrape_date(date_string, league_name, league_code):

    url = (
        f"https://www.espn.com/soccer/scoreboard/"
        f"_/date/{date_string}/league/{league_code}"
    )

    try:

        response = requests.get(
            url,
            headers=HEADERS,
            timeout=20
        )

        if response.status_code != 200:
            print(
                f"Failed: {league_name} "
                f"{date_string} "
                f"HTTP {response.status_code}"
            )

            return []

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        events = soup.select("section.Scoreboard")

        matches = []

        for event in events:

            teams = event.select(
                ".ScoreCell__TeamName"
            )

            scores = event.select(
                ".ScoreCell__Score"
            )

            if len(teams) >= 2 and len(scores) >= 2:

                home_team = teams[0].get_text(
                    strip=True
                )

                away_team = teams[1].get_text(
                    strip=True
                )

                home_score = scores[0].get_text(
                    strip=True
                )

                away_score = scores[1].get_text(
                    strip=True
                )

                matches.append({
                    "date": date_string,
                    "competition": league_name,
                    "season": "2025/2026",
                    "home_team": home_team,
                    "away_team": away_team,
                    "home_score": home_score,
                    "away_score": away_score
                })

        return matches

    except requests.RequestException as error:

        print(
            f"Request error: "
            f"{league_name} {date_string}: {error}"
        )

        return []


# ==========================================
# DATE RANGE
# ==========================================

start_date = date(2025, 8, 1)
end_date = date(2026, 5, 31)

dates = []

current_date = start_date

while current_date <= end_date:

    dates.append(
        current_date.strftime("%Y%m%d")
    )

    current_date += timedelta(days=1)


# ==========================================
# SCRAPING
# ==========================================

all_matches = []

total_requests = len(dates) * len(LEAGUES)

request_number = 0


for league_name, league_code in LEAGUES.items():

    print("\n================================")
    print(league_name)
    print("================================")

    for date_string in dates:

        request_number += 1

        matches = scrape_date(
            date_string,
            league_name,
            league_code
        )

        all_matches.extend(matches)

        if matches:

            print(
                f"{date_string}: "
                f"{len(matches)} matches"
            )

        # Avoid sending requests too quickly
        time.sleep(1)


# ==========================================
# DATAFRAME
# ==========================================

df = pd.DataFrame(all_matches)


# Remove duplicate matches

df = df.drop_duplicates(
    subset=[
        "date",
        "competition",
        "home_team",
        "away_team"
    ]
)


# ==========================================
# SAVE DATA
# ==========================================

df.to_csv(
    "football_matches_2025_26.csv",
    index=False
)


# ==========================================
# RESULTS
# ==========================================

print("\n================================")
print("SCRAPING COMPLETE")
print("================================")

print("Total unique matches:", len(df))

print("\nMatches by competition:")

print(
    df["competition"]
    .value_counts()
)

print("\nMissing values:")

print(
    df.isnull().sum()
)

print("\nDuplicates:")

print(
    df.duplicated().sum()
)

print("\nSaved file:")

print(
    "football_matches_2025_26.csv"
)