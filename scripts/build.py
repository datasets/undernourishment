"""Build the CSVs in data/ from archive/fs.zip (FAOSTAT Suite of Food Security Indicators).
    python3 scripts/build.py      (standard library only)

data/undernourishment-by-country.csv   3-year averages by country (FAO publishes country values only as 3-year averages)
data/undernourishment-regions.csv      annual values for the world, regions and country groups
FAO reports small values as "<2.5" (percent) or "<0.1" (million): the number column is then blank and
the *_below column holds the threshold. The build stops if a check fails.
"""
import csv, io, sys, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
z = zipfile.ZipFile(ROOT / "archive" / "fs.zip")
rows = csv.DictReader(io.TextIOWrapper(z.open("Food_Security_Data_E_All_Data_(Normalized).csv"), encoding="latin1"))

COUNTRY = {"210041": "undernourishment_pct", "210011": "undernourished_millions", "210091": "food_insecurity_moderate_or_severe_pct", "210401": "food_insecurity_severe_pct"}
ANNUAL = {"210040": "undernourishment_pct", "210010": "undernourished_millions"}
AGG_BELOW_5000 = {"420", "351"}  # Sub-Saharan Africa; China incl. Hong Kong, Macao and Taiwan (41 is mainland China)

def fail(m):
    sys.exit(f"build: {m}")

def parse(v):
    v = v.strip()
    if v == "":
        return "", ""
    if v.startswith("<"):
        return "", float(v[1:])
    x = float(v)
    if x < 0:
        fail(f"negative {v}")
    return x, ""

country, annual, groups = {}, {}, {}
for r in rows:
    if r["Element"] != "Value":
        continue  # confidence bounds (food insecurity only) are left in the archive
    code, ic = r["Area Code"], r["Item Code"]
    is_agg = int(code) >= 5000 or code in AGG_BELOW_5000
    if ic in COUNTRY and not is_agg:
        k = (code, r["Year"])
        o = country.setdefault(k, {"m49": r["Area Code (M49)"].lstrip("'"), "country": r["Area"], "period": r["Year"]})
        col = COUNTRY[ic]
        if col in o:
            fail(f"duplicate {k} {ic}")
        o[col], o[col + "_below"] = parse(r["Value"])
    elif ic in ANNUAL and is_agg:
        k = (code, r["Year"])
        o = annual.setdefault(k, {"m49": r["Area Code (M49)"].lstrip("'"), "area": r["Area"], "year": int(r["Year"])})
        col = ANNUAL[ic]
        if col in o:
            fail(f"duplicate {k} {ic}")
        o[col], o[col + "_below"] = parse(r["Value"])

ccols = ["m49", "country", "period", "end_year"] + [c for v in COUNTRY.values() for c in (v, v + "_below")]
crow = []
for (code, period), o in country.items():
    a, b = period.split("-")
    if int(b) - int(a) != 2:
        fail(f"period {period}")
    o["end_year"] = int(b)
    if not any(o.get(c) != "" and o.get(c) is not None for c in ccols[4:]):
        continue
    crow.append({c: o.get(c, "") for c in ccols})
crow.sort(key=lambda o: (o["country"], o["end_year"]))

acols = ["m49", "area", "year"] + [c for v in ANNUAL.values() for c in (v, v + "_below")]
arow = sorted(({c: o.get(c, "") for c in acols} for o in annual.values()), key=lambda o: (o["area"] != "World", o["area"], o["year"]))

# Checks
w = {o["year"]: o for o in arow if o["area"] == "World"}
if min(w) != 2000 or max(w) < 2025:
    fail(f"world years {min(w)}-{max(w)}")
if not (500 < w[2024]["undernourished_millions"] < 800):
    fail("world 2024 undernourished out of range")
for o in arow + crow:
    for c in ("undernourishment_pct", "food_insecurity_moderate_or_severe_pct", "food_insecurity_severe_pct"):
        if isinstance(o.get(c), float) and o[c] > 100:
            fail(f"{c} over 100: {o}")
for o in crow:
    if isinstance(o.get("food_insecurity_severe_pct"), float) and isinstance(o.get("food_insecurity_moderate_or_severe_pct"), float) and o["food_insecurity_severe_pct"] > o["food_insecurity_moderate_or_severe_pct"] + 0.05:
        fail(f"severe above moderate-or-severe: {o['country']} {o['period']}")
if len({o["m49"] for o in crow}) < 180:
    fail("too few countries")

def write(name, cols, objs):
    with open(ROOT / "data" / name, "w", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        wr.writeheader()
        wr.writerows(objs)
    print(f"{name}: {len(objs)} rows")

write("undernourishment-by-country.csv", ccols, crow)
write("undernourishment-regions.csv", acols, arow)
