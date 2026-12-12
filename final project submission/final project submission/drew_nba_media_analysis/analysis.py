"""Validate and regenerate Drew's final media dataset, audit tables and figures.

Inputs are versioned CSVs. No network access needed. This script checks structure
and computes results; it cannot certify the accuracy of interpretation or facts.
"""
from collections import Counter
from datetime import date
from pathlib import Path
import csv
import json
import sys
import unicodedata

BASE = Path(__file__).resolve().parent
DATA, REPORTS, FIGURES = (BASE / name for name in ("data", "reports", "figures"))
FRAMES = ("national_representative", "multiple_belonging", "commercial_market",
          "local_hero", "global_celebrity", "diasporic_connection", "international_recognition")
EVIDENCE = ("no_audience_claim", "anecdotal_observation", "player_or_coach_quote",
            "direct_audience_quote", "journalist_inference", "measured_data", "league_or_team_claim")
PROVENANCE = ("institutional", "independent")
SEASONS = ("2024-25", "2025-26")
AGGREGATE = "International NBA players"
EXPECTED_IDS = {f"NBA{i:03d}" for i in range(1, 26)}

def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))

def write_csv(path, rows):
    if not rows:
        raise ValueError(f"Cannot write empty output: {path.name}")
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

def require(condition, message):
    if not condition:
        raise ValueError(message)

def unique_index(rows, field):
    index = {row[field]: row for row in rows}
    require(len(index) == len(rows), f"Duplicate {field}")
    return index

def normalize_name(value):
    # Only canonical Unicode decomposition, accent removal, case and whitespace.
    # No fuzzy matches; the source spellings are retained.
    return " ".join("".join(c for c in unicodedata.normalize("NFKD", value)
                             if not unicodedata.combining(c)).casefold().split())

def build_media():
    initial = read_csv(DATA / "inherited_nba_media_dataset.csv")
    reviews = read_csv(BASE / "reviews/nba_review_log.csv")
    init_i = unique_index(initial, "item_id")
    review_i = unique_index(reviews, "item_id")
    require(set(init_i) == set(review_i) == EXPECTED_IDS, "Unexpected article IDs or unmatched review")
    require(len({r["source_url"] for r in initial}) == len(initial), "Duplicate URLs")
    combined = []
    for item_id in sorted(init_i):
        a, b = init_i[item_id], review_i[item_id]
        require(a["provenance"] in PROVENANCE and a["language"] == "English", f"Invalid source: {item_id}")
        require(a["source_url"].startswith("https://") and a["evidence_locator"].strip(), f"Missing source evidence: {item_id}")
        require(b["cultural_frame"] in FRAMES and b["audience_evidence"] in EVIDENCE, f"Invalid code: {item_id}")
        require(b["source_verified"] in ("yes", "subscription_needed", "no"), f"Invalid access: {item_id}")
        require(b["review_status"] == "student_verified" and b["evidence_note"].strip(), f"Missing documented review: {item_id}")
        decision = b["coding_decision"].split()[0]
        require(decision in ("confirmed", "revised"), f"Unexpected coding decision: {item_id}")
        date.fromisoformat(b["review_date"])
        date.fromisoformat(a["accessed_date"])
        if a["source_date"]:
            require(date(2017,1,1) <= date.fromisoformat(a["source_date"]) <= date(2026,10,22),
                    f"Source date out of scope: {item_id}")
        else:
            require(a["date_basis"] == "not_displayed", f"Unexplained missing date: {item_id}")
        # Retain all initial information; mark overlapping fields as inherited.
        row = {("initial_" + key if key in ("evidence_note", "review_status", "reviewer") else key): value
               for key, value in a.items()}
        row.update({key: value for key, value in b.items() if key != "item_id"})
        row["decision_type"] = decision
        combined.append(row)
    write_csv(DATA / "nba_media_final.csv", combined)
    return combined

def cross_tab(media, field, categories):
    counts = Counter((r["provenance"], r[field]) for r in media)
    sizes = Counter(r["provenance"] for r in media)
    return [{field: c, "institutional_count": counts["institutional", c],
             "institutional_n": sizes["institutional"],
             "independent_count": counts["independent", c], "independent_n": sizes["independent"],
             "total": sum(counts[p, c] for p in PROVENANCE)} for c in categories]

def audit_roster(media):
    named = {normalize_name(r["subject"]): r["subject"] for r in media if r["subject"] != AGGREGATE}
    snap = read_csv(DATA / "roster_audit_snapshot.csv")
    index = {(r["season"], normalize_name(r["roster_name"])): r for r in snap}
    require(len(index) == len(snap), "Duplicate player-season rows")
    require(set(index) == {(s, n) for s in SEASONS for n in named}, "Roster inputs missing or unexpected named player")
    result, player_result = [], []
    for n, display in sorted(named.items()):
        articles = [r for r in media if normalize_name(r["subject"]) == n]
        ids = "|".join(r["item_id"] for r in articles)
        first, second = [index[s,n] for s in SEASONS]
        for s in SEASONS:
            a = index[s,n]
            require(all(a[k] for k in ("country_label","team_at_opening","source_url","locator","collection_date","review_status")),
                    f"Missing audit metadata: {a['roster_name']}")
            date.fromisoformat(a["release_date"]); date.fromisoformat(a["collection_date"])
            require(a["review_status"] in ("ai_extracted_pending_student_review","student_verified"),
                    "Unexpected audit review status")
            result.append({**a, "media_subject": display, "media_item_ids": ids,
                           "media_article_count": len(articles),
                           "country_field": "stated", "team_field": "stated",
                           "additional_tie_field": "stated" if a["additional_tie"] else "blank",
                           "citizenship_field": "not_in_table_schema",
                           "national_team_field": "not_in_table_schema",
                           "audience_field": "not_in_table_schema",
                           "identity_narrative_field": "not_in_table_schema"})
        player_result.append({"media_subject": display, "media_item_ids": ids, "media_article_count": len(articles),
                              "country_2024_25": first["country_label"], "country_2025_26": second["country_label"],
                              "tie_2024_25": first["additional_tie"], "tie_2025_26": second["additional_tie"],
                              "team_2024_25": first["team_at_opening"], "team_2025_26": second["team_at_opening"],
                              "country_changed": "yes" if first["country_label"] != second["country_label"] else "no",
                              "tie_changed": "yes" if first["additional_tie"] != second["additional_tie"] else "no",
                              "team_changed": "yes" if first["team_at_opening"] != second["team_at_opening"] else "no"})
    write_csv(DATA / "roster_audit.csv", result)
    write_csv(DATA / "player_comparison.csv", player_result)
    return result, player_result

def make_chart(tables):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.ticker import MaxNLocator
    for field, rows, filename, title in (
        ("cultural_frame", tables[0], "cultural_frames.png", "How international NBA players are portrayed"),
        ("audience_evidence", tables[1], "audience_evidence.png", "What supports audience-related claims?")):
        fig, ax = plt.subplots(figsize=(10, 5.5), layout="constrained")
        y = list(range(len(rows)))
        inst = [r["institutional_count"] for r in rows]
        ind = [r["independent_count"] for r in rows]
        ax.barh([i-.18 for i in y], inst, height=.32, color="#285D91", label=f"Institutional (n={rows[0]['institutional_n']})")
        ax.barh([i+.18 for i in y], ind, height=.32, color="#CC7825", label=f"Independent (n={rows[0]['independent_n']})")
        for i, (u,v) in enumerate(zip(inst,ind)):
            ax.text(u+.04, i-.18, str(u), va="center", fontsize=10)
            ax.text(v+.04, i+.18, str(v), va="center", fontsize=10)
        ax.set_yticks(y, [r[field].replace("_"," ").capitalize() for r in rows])
        ax.invert_yaxis()
        ax.set_xlim(0, max(inst+ind)+1.2)
        ax.xaxis.set_major_locator(MaxNLocator(integer=True))
        ax.set_xlabel(f"Number of articles ({sum(r['total'] for r in rows)} purposively selected)")
        ax.set_title(title, loc="left", fontweight="bold", fontsize=15)
        ax.spines[["top","right","left"]].set_visible(False)
        ax.grid(axis="x", alpha=.18)
        ax.set_axisbelow(True)
        ax.legend(loc="lower right", frameon=False)
        fig.savefig(FIGURES / filename, dpi=170)
        plt.close(fig)

def run():
    REPORTS.mkdir(exist_ok=True); FIGURES.mkdir(exist_ok=True)
    media = build_media()
    frames = cross_tab(media, "cultural_frame", FRAMES)
    evidence = cross_tab(media, "audience_evidence", EVIDENCE)
    write_csv(REPORTS / "frame_by_provenance.csv", frames)
    write_csv(REPORTS / "audience_by_provenance.csv", evidence)
    audit, players = audit_roster(media)
    summary = {
        "media_articles": len(media), "provenance": dict(Counter(r["provenance"] for r in media)),
        "frames": dict(Counter(r["cultural_frame"] for r in media)),
        "audience_evidence": dict(Counter(r["audience_evidence"] for r in media)),
        "decision_type": dict(Counter(r["decision_type"] for r in media)),
        "subscription_items": [r["item_id"] for r in media if r["source_verified"] == "subscription_needed"],
        "undated_items": [r["item_id"] for r in media if not r["source_date"]],
        "initial_scope": dict(Counter(r["inspected_scope"] for r in media)),
        "named_players": len(players), "named_articles": sum(r["media_article_count"] for r in players),
        "excluded_aggregate_items": [r["item_id"] for r in media if r["subject"] == AGGREGATE],
        "roster_player_seasons": len(audit),
        "ties_stated_by_season": {s: sum(bool(r["additional_tie"]) for r in audit if r["season"] == s) for s in SEASONS},
        "team_changes": [r["media_subject"] for r in players if r["team_changed"] == "yes"],
        "country_changes": [r["media_subject"] for r in players if r["country_changed"] == "yes"],
        "tie_changes": [r["media_subject"] for r in players if r["tie_changed"] == "yes"],
        "roster_review_status": dict(Counter(r["review_status"] for r in audit)),
    }
    (REPORTS / "quality_report.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
    make_chart((frames,evidence))
    print(json.dumps(summary, indent=2, ensure_ascii=False))
    return summary

if __name__ == "__main__":
    run()
