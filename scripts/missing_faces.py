import csv, re, sys
from pathlib import Path

GRAPHICS = Path("/run/media/prospero/DataTraveler/FM27/graphics/sortitoutsi")

def covered_uids(config_path, kind):
    """UIDs with a record of the given kind ('portrait' or 'icon') in a config.xml."""
    pattern = re.compile(rf'to="graphics/pictures/person/(\d+)/{kind}"')
    text = config_path.read_text(encoding="utf-8", errors="ignore")
    return set(pattern.findall(text))

faces = covered_uids(GRAPHICS / "faces" / "config.xml", "portrait")
icons = covered_uids(GRAPHICS / "iconfaces" / "config.xml", "icon")
print(f"face records: {len(faces)}, icon records: {len(icons)}")

missing = []
with open("data/efl_players.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        uid = row["unique_id"]
        row["has_face"] = uid in faces
        row["has_icon"] = uid in icons
        if not row["has_face"] or not row["has_icon"]:
            missing.append(row)

with open("data/missing_faces.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(
        f, fieldnames=["name", "age", "club_name", "division", "unique_id", "has_face", "has_icon"]
    )
    writer.writeheader()
    writer.writerows(missing)

no_face = sum(1 for r in missing if not r["has_face"])
no_icon = sum(1 for r in missing if not r["has_icon"])
print(f"{len(missing)} EFL players missing something: {no_face} no face, {no_icon} no icon")