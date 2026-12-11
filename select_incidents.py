"""
Reproducible incident selection for the CIS 5370 healthcare ransomware project.

Rule (from the assignment):
  1. Use Ransomware Decade v1.0.0 (incidents.csv).
  2. Keep sector == "Healthcare" with incident-date in 2020-2023.
  3. Within each year, sort by the SHA-256 hash of the uuid (UTF-8, ascending).
  4. Take the first 6 eligible records per year. A record is ineligible if it
     appears in data/exclusion_log.csv (each exclusion has a written reason).

Usage:
  python select_incidents.py                       # uses data/raw/incidents.csv if present,
                                                   # otherwise the ranked export in data/candidates.csv
  python select_incidents.py --incidents path/to/incidents.csv

Outputs (in outputs/):
  ranked_candidates.csv   every candidate with its SHA-256 hash and rank within its year
  selected_24.csv         the final 24 incidents (6 per year)

The selection logic comes from the team's original Colab notebook
(Ransomeware_Incidents_Selection.ipynb), rewritten as a plain script so it runs
outside Colab.
"""

import argparse
import hashlib
import os
import sys

import pandas as pd

YEARS = [2020, 2021, 2022, 2023]
PER_YEAR = 6
HERE = os.path.dirname(os.path.abspath(__file__))


def sha256_of(uuid: str) -> str:
    return hashlib.sha256(uuid.encode("utf-8")).hexdigest()


def rank_from_dataset(path: str) -> pd.DataFrame:
    """Filter and rank the full Ransomware Decade incidents.csv."""
    df = pd.read_csv(path, dtype=str)
    dates = pd.to_datetime(df["incident-date"], format="%Y-%m-%d", errors="coerce")
    keep = df["sector"].eq("Healthcare") & dates.ge("2020-01-01") & dates.lt("2024-01-01")
    out = df.loc[keep].copy()
    out["year"] = dates[keep].dt.year.astype(int)

    if out["uuid"].isna().any() or out["uuid"].duplicated().any():
        sys.exit("Missing or duplicate uuids in the filtered records. Fix before ranking.")

    out = out.rename(columns={"victim": "organization", "incident-date": "incident_date"})
    out["sha256"] = out["uuid"].apply(sha256_of)
    out = out.sort_values(["year", "sha256"]).reset_index(drop=True)
    out["rank_within_year"] = out.groupby("year").cumcount() + 1

    print("Healthcare incidents per year, 2020-2023:")
    counts = out.groupby("year").size()
    for y in YEARS:
        print(f"  {y}: {counts.get(y, 0)}")
    print(f"  total: {len(out)}")
    return out[["uuid", "organization", "incident_date", "year", "sha256", "rank_within_year"]]


def rank_from_export(path: str) -> pd.DataFrame:
    """Fallback: re-rank the candidate export saved in data/candidates.csv."""
    df = pd.read_csv(path, dtype=str)
    df["year"] = df["year"].astype(int)
    df["sha256"] = df["uuid"].apply(sha256_of)
    df = df.sort_values(["year", "sha256"]).reset_index(drop=True)
    df["rank_within_year"] = df.groupby("year").cumcount() + 1
    print(f"Using the ranked candidate export ({len(df)} records).")
    print("Download incidents.csv from https://zenodo.org/records/15571866 to rerun from scratch.")
    return df[["uuid", "organization", "incident_date", "year", "sha256", "rank_within_year"]]


def select(ranked: pd.DataFrame, excluded: set) -> pd.DataFrame:
    rows = []
    for year in YEARS:
        pool = ranked[ranked["year"] == year]
        picked = pool[~pool["uuid"].isin(excluded)].head(PER_YEAR)
        if len(picked) < PER_YEAR:
            sys.exit(f"Only {len(picked)} eligible records for {year}. Add more candidates.")
        skipped = pool[(pool["rank_within_year"] <= picked["rank_within_year"].max())
                       & pool["uuid"].isin(excluded)]
        print(f"{year}: selected ranks {picked['rank_within_year'].tolist()}, "
              f"skipped {len(skipped)} excluded record(s)")
        rows.append(picked)
    return pd.concat(rows).reset_index(drop=True)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--incidents", default=os.path.join(HERE, "data", "raw", "incidents.csv"))
    p.add_argument("--candidates", default=os.path.join(HERE, "data", "candidates.csv"))
    p.add_argument("--exclusions", default=os.path.join(HERE, "data", "exclusion_log.csv"))
    p.add_argument("--coded", default=os.path.join(HERE, "data", "coded_incidents.csv"))
    p.add_argument("--out", default=os.path.join(HERE, "outputs"))
    a = p.parse_args()

    if os.path.exists(a.incidents):
        ranked = rank_from_dataset(a.incidents)
    else:
        ranked = rank_from_export(a.candidates)

    excl = pd.read_csv(a.exclusions, dtype=str)
    print(f"Exclusion log: {len(excl)} records excluded, each with a reason.")
    selected = select(ranked, set(excl["uuid"]))

    os.makedirs(a.out, exist_ok=True)
    ranked.to_csv(os.path.join(a.out, "ranked_candidates.csv"), index=False)
    selected.to_csv(os.path.join(a.out, "selected_24.csv"), index=False)
    print(f"\nSelected {len(selected)} incidents -> {os.path.join(a.out, 'selected_24.csv')}")

    # Check the selection against the incidents the team actually coded.
    if os.path.exists(a.coded):
        coded = set(pd.read_csv(a.coded, dtype=str)["incident_id"])
        chosen = set(selected["uuid"])
        if coded == chosen:
            print("Check passed: the 24 selected uuids match data/coded_incidents.csv.")
        else:
            print("WARNING: selection does not match coded incidents.")
            print("  selected but not coded:", sorted(chosen - coded))
            print("  coded but not selected:", sorted(coded - chosen))


if __name__ == "__main__":
    main()
