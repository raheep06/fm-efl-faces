import csv, json

DIVISIONS = {
    "8": "Championship",
    "9": "EFL League One",
    "10": "EFL League Two",
}

# team_id -> club name, form the teams JSON inside clubs.csv
team_to_club = {}
with open("data/clubs.csv") as f:
    reader = csv.DictReader(f)
    for row in reader:
        if row["teams"]:
            for team in json.loads(row["teams"]):
                team_to_club[team["team_id"]] = row["name"] # Map team ID to club name

# club name -> division, from fixtures in the three EFL competitions
club_division = {}
with open("data/fixtures.csv") as f:
    reader = csv.DictReader(f)
    for row in reader:
        division = DIVISIONS.get(row["competition_id"])
        if division is None:
            continue
        for side in ("home_team_id", "away_team_id"):
            club = team_to_club.get(int(row[side]))
            if club:
                club_division[club] = division

assert len(club_division) == 72, f"expected 72 EFL clubs, got {len(club_division)}"

# Keep only players whose club is an EFL club
count = 0
with open("data/all_players.csv", newline="", encoding="utf-8") as fin, \
        open("data/efl_players.csv", "w", newline="", encoding="utf-8") as fout:
    writer = csv.writer(fout)
    writer.writerow(["name", "age", "club_name", "division", "unique_id"])
    for row in csv.DictReader(fin):
        division = club_division.get(row["club_name"])
        if division:
            writer.writerow([
                row["name"],
                row["age"],
                row["club_name"],
                division,
                row["unique_id"],
            ])
            count += 1

print(f"{count} EFL players written to data/efl_players.csv")