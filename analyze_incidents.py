"""
Comparative analysis of the 24 coded healthcare ransomware incidents.

Reads data/coded_incidents.csv (one row per affected service and effect) and
produces incident-level results, a service-to-workflow disruption table and a
reporting-gaps chart.

Usage:
  python analyze_incidents.py

Outputs (in outputs/):
  incident_summary.csv        one row per incident: effect, workaround and recovery status
  results_summary.csv         counts used in the presentation (out of 24)
  service_to_workflow.csv     affected service x operational effect (number of incidents)
  results_by_year.csv         effect / workaround / recovery counts per year
  reporting_gaps.png          stacked bars of reported vs. missing information
  summary.md                  short written summary of the numbers

Counting rules (from the coding guide, v2):
  - Every incident is counted once per question, even if it has several rows.
  - Effect on care: "Reported" if any row reports an effect, otherwise
    "Reported absent" if any row says care was not affected, otherwise "Not reported".
  - Workaround: "Reported" if any row reports one, otherwise "Not reported".
  - Recovery: the furthest stage any row reaches
    (Operations resumed > Technical restoration > Ongoing limitations), otherwise "Not reported".
"""

import argparse
import os

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
STAGES = ["Operations resumed", "Technical restoration", "Ongoing limitations"]
BLANKS = {"", "not reported", "not established", "nan"}


def clean(value) -> str:
    value = "" if pd.isna(value) else str(value).strip()
    return "" if value.lower() in BLANKS else value


def category(value: str) -> str:
    """Collapse free-text 'Other (describe): ...' values to 'Other'."""
    value = clean(value)
    if value.lower().startswith("other"):
        return "Other"
    if value.lower().startswith("network-wide"):
        return "Network-wide"
    return value


def summarize_incident(rows: pd.DataFrame) -> pd.Series:
    eff = rows["effect_status"].map(clean).str.lower()
    if (eff == "reported").any():
        effect = "Reported"
    elif (eff == "reported absent").any():
        effect = "Reported absent"
    else:
        effect = "Not reported"

    wk = rows["workaround_status"].map(clean).str.lower()
    workaround = "Reported" if (wk == "reported").any() else "Not reported"

    stages = set(rows["recovery_stage"].map(clean))
    recovery = next((s for s in STAGES if s in stages), "Not reported")

    return pd.Series({
        "year": rows["year"].iloc[0],
        "organization": rows["organization"].iloc[0],
        "rows_coded": len(rows),
        "effect_on_care": effect,
        "workaround": workaround,
        "recovery": recovery,
    })


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--coded", default=os.path.join(HERE, "data", "coded_incidents.csv"))
    p.add_argument("--out", default=os.path.join(HERE, "outputs"))
    a = p.parse_args()
    os.makedirs(a.out, exist_ok=True)

    df = pd.read_csv(a.coded, dtype=str)
    n = df["incident_id"].nunique()
    print(f"Loaded {len(df)} coded rows covering {n} incidents.")

    inc = df.groupby("incident_id", sort=False).apply(summarize_incident, include_groups=False)
    inc = inc.reset_index().sort_values(["year", "organization"])
    inc.to_csv(os.path.join(a.out, "incident_summary.csv"), index=False)

    # Headline counts (out of all incidents).
    order = {
        "effect_on_care": ["Reported", "Reported absent", "Not reported"],
        "workaround": ["Reported", "Not reported"],
        "recovery": STAGES + ["Not reported"],
    }
    rows = []
    for field, values in order.items():
        counts = inc[field].value_counts()
        for v in values:
            rows.append({"question": field, "value": v, "incidents": int(counts.get(v, 0)), "out_of": n})
    summary = pd.DataFrame(rows)
    summary.to_csv(os.path.join(a.out, "results_summary.csv"), index=False)

    print("\nResults (incidents out of %d):" % n)
    for field in order:
        part = summary[summary["question"] == field]
        print(f"  {field:15s} " + ", ".join(f"{r.value}: {r.incidents}" for r in part.itertuples()))

    # Service-to-workflow disruption table: incidents with a reported effect only.
    rep = df[df["effect_status"].map(clean).str.lower() == "reported"].copy()
    rep["service"] = rep["affected_service"].map(category)
    rep["effect"] = rep["operational_effect"].map(category)
    table = (rep.drop_duplicates(["incident_id", "service", "effect"])
                .pivot_table(index="service", columns="effect", values="incident_id",
                             aggfunc="nunique", fill_value=0))
    table["Total incidents"] = rep.groupby("service")["incident_id"].nunique()
    table = table.sort_values("Total incidents", ascending=False)
    table.to_csv(os.path.join(a.out, "service_to_workflow.csv"))
    print("\nService-to-workflow table (incidents with a reported effect):")
    print(table.to_string())

    # By year.
    by_year = pd.concat({
        "effect_reported": inc[inc["effect_on_care"] == "Reported"].groupby("year").size(),
        "workaround_reported": inc[inc["workaround"] == "Reported"].groupby("year").size(),
        "recovery_reported": inc[inc["recovery"] != "Not reported"].groupby("year").size(),
        "incidents": inc.groupby("year").size(),
    }, axis=1).fillna(0).astype(int)
    by_year.to_csv(os.path.join(a.out, "results_by_year.csv"))

    # Reporting-gaps chart.
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt

        colors = {"Reported": "#1C7C7C", "Reported absent": "#14213D",
                  "Technical restoration": "#1C7C7C", "Ongoing limitations": "#C8612A",
                  "Operations resumed": "#14213D", "Not reported": "#C9D0D8"}
        labels = {"effect_on_care": "Effect on care", "workaround": "Workaround", "recovery": "Recovery"}
        fig, ax = plt.subplots(figsize=(9, 3.2))
        for i, field in enumerate(reversed(list(order))):
            left = 0
            for v in order[field]:
                c = int((inc[field] == v).sum())
                if c == 0:
                    continue
                ax.barh(i, c, left=left, color=colors[v], edgecolor="white")
                ax.text(left + c / 2, i, f"{c} {v.lower()}", ha="center", va="center", fontsize=9,
                        color="#14213D" if v == "Not reported" else "white")
                left += c
        ax.set_yticks(range(3), [labels[f] for f in reversed(list(order))])
        ax.set_xlim(0, n)
        ax.set_xlabel(f"Incidents (n = {n})")
        for s in ["top", "right"]:
            ax.spines[s].set_visible(False)
        fig.tight_layout()
        fig.savefig(os.path.join(a.out, "reporting_gaps.png"), dpi=200)
        print("\nSaved chart: outputs/reporting_gaps.png")
    except ImportError:
        print("\nmatplotlib not installed; skipped the chart.")

    # Short written summary.
    get = lambda f, v: int((inc[f] == v).sum())
    text = f"""# Results summary ({n} incidents)

- Effect on care: {get('effect_on_care', 'Reported')} reported, {get('effect_on_care', 'Reported absent')} reported absent, {get('effect_on_care', 'Not reported')} not reported.
- Workaround: {get('workaround', 'Reported')} reported, {get('workaround', 'Not reported')} not reported.
- Recovery: {get('recovery', 'Technical restoration')} technical restoration, {get('recovery', 'Ongoing limitations')} ongoing limitations, {get('recovery', 'Operations resumed')} operations resumed, {get('recovery', 'Not reported')} not reported.

No source confirmed a full return to normal operations. Missing information is
reported as "Not reported" and is never treated as evidence that no disruption happened.
"""
    with open(os.path.join(a.out, "summary.md"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
