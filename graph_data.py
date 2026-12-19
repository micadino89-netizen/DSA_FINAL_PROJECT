
LOCATIONS = [
    "Brgy. Guindaulan",
    "Brgy. Kailingan",
    "Brgy. Bantolinao",
    "Brgy. Ligaya",
    "Brgy. Jamoog",
    "Brgy. Salhag",
    "Rosario Church Parish",
    "Rosario Mini Park",
    "Rosario Municipal Unit",
    "Salhag Noos Falls",
    "Ligaya Binuga Hills",
    "Jamoog Pungkay",
    "Guindaulan Dalugdugun Hills",
    "Guindaulan Bitay Falls",
    "Rosario National High School",
]

CONNECTIONS = [
    ("Rosario Municipal Unit", "Rosario Church Parish"),
    ("Rosario Municipal Unit", "Brgy. Ligaya"),
    ("Rosario Church Parish", "Rosario Mini Park"),
    ("Rosario Church Parish", "Brgy. Kailingan"),
    ("Rosario Mini Park", "Rosario National High School"),
    ("Rosario Mini Park", "Brgy. Ligaya"),
    ("Brgy. Ligaya", "Ligaya Binuga Hills"),
    ("Brgy. Ligaya", "Brgy. Jamoog"),
    ("Brgy. Jamoog", "Jamoog Pungkay"),
    ("Brgy. Jamoog", "Brgy. Salhag"),
    ("Brgy. Salhag", "Salhag Noos Falls"),
    ("Rosario National High School", "Brgy. Kailingan"),
    ("Brgy. Kailingan", "Brgy. Bantolinao"),
    ("Brgy. Bantolinao", "Brgy. Guindaulan"),
    ("Brgy. Guindaulan", "Guindaulan Dalugdugun Hills"),
    ("Brgy. Guindaulan", "Guindaulan Bitay Falls"),
    ("Ligaya Binuga Hills", "Jamoog Pungkay"),
]

GRAPH = {name: [] for name in LOCATIONS}

for a, b in CONNECTIONS:
    GRAPH[a].append(b)
    GRAPH[b].append(a)

print("\n========== ROSARIO LOCATION GRAPH ==========\n")

for location in GRAPH:
    print(location)
    for neighbor in GRAPH[location]:
        print("   ->", neighbor)
    print()

print("========== END OF LOCATION GRAPH ==========")
print("Total Locations:", len(LOCATIONS))
print("Total Connections:", len(CONNECTIONS))
