"""Day 1 - Reading the destinations dataset with plain Python.
Concepts: files, lists, dictionaries, loops, if, functions.
"""
import csv

# ---------- Setup: load the CSV into a list of dictionaries ----------
with open("data/destinations.csv", encoding="utf-8") as f:
    destinations = list(csv.DictReader(f))

print("Total destinations:", len(destinations))
print("First row:", destinations[0])


# ---------- Task 1: destinations above 3,000 m ----------
print("\n--- Task 1: destinations above 3,000 m ---")
for d in destinations:
    altitude = int(d["altitude_m"])      # CSV values are text, so convert to a number
    if altitude > 3000:
        print(f"{d['name']}: {altitude} m")


# ---------- Task 2: filter by difficulty with a function ----------
def by_difficulty(level):
    """Return the names of all destinations with the given difficulty."""
    result = []
    for d in destinations:
        if d["difficulty"] == level:
            result.append(d["name"])
    return result


print("\n--- Task 2: by difficulty ---")
for level in ["easy", "moderate", "hard"]:
    names = by_difficulty(level)
    print(f"{level} ({len(names)}): {', '.join(names)}")


# ---------- Task 3: count destinations per province ----------
print("\n--- Task 3: destinations per province ---")
counts = {}
for d in destinations:
    province = d["province"]
    if province in counts:
        counts[province] += 1            # seen before: add 1
    else:
        counts[province] = 1             # first time: start at 1

for province, n in sorted(counts.items(), key=lambda item: item[1], reverse=True):
    print(f"{province}: {n}")