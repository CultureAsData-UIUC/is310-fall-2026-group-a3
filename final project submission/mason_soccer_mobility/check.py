import csv
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
GROUP_SUBJECTS = {"USMNT players", "USMNT newcomers"}
ROSTER_DATE = "2026-05-26"
ACCESSED_DATE = "2026-12-05"
ROSTER_URL = "https://www.ussoccer.com/stories/2026/05/usmnt/meet-the-team-world-cup-roster"
EVIDENCE_FIELDS = {
    "youth": "youth_evidence",
    "club_history": "club_history_evidence",
    "family_move": "family_move_evidence",
    "eligibility": "eligibility_evidence",
    "association_choice": "association_choice_evidence",
}
CARD_FIELDS = ("roster_card", "birthplace", "hometown", "roster_club", "profile_url")
LABELS = {
    "youth": "Named youth training",
    "club_history": "Club history or move",
    "family_move": "Explicit family move",
    "eligibility": "Explicit eligibility or passport",
    "association_choice": "Explicit national-team choice or switch",
}


def read(name):
    with (ROOT / name).open(encoding="utf-8-sig", newline="") as source:
        return list(csv.DictReader(source))


def require_unique(rows, field):
    values = [row[field] for row in rows]
    if "" in values or len(set(values)) != len(values):
        raise ValueError(f"Missing or duplicate {field}")


def validate_accounts(accounts, transfers):
    for field in ("item_id", "source_url"):
        require_unique(accounts, field)
    by_id = {row["item_id"]: row for row in accounts}
    for row in accounts:
        for field in ("evidence_note", "evidence_locator", "basis", "pathway",
                      "frame", "checked_url", "passage_access"):
            if not row[field].strip():
                raise ValueError(f"{row['item_id']} missing {field}")
        for field in ("source_date", "accessed_date", "passage_checked"):
            date.fromisoformat(row[field])
        if row["review_status"] != "provisional" and not row["reviewer"].strip():
            raise ValueError(f"{row['item_id']} lacks a named reviewer")
    for transfer in transfers:
        for item in transfer["account_ids"].split("|"):
            if by_id[item]["subject"] != transfer["player"]:
                raise ValueError(f"Player mismatch for {item}")
        announced = date.fromisoformat(transfer["announcement_date"])
        effective = date.fromisoformat(transfer["league_transfer_date"])
        if announced > effective:
            raise ValueError("Check the transfer chronology")


def join_profiles(accounts, snapshot):
    subjects = defaultdict(list)
    for row in accounts:
        if row["subject"] not in GROUP_SUBJECTS:
            subjects[row["subject"]].append(row["item_id"])

    require_unique(snapshot, "player")
    profiles = {row["player"]: row for row in snapshot}
    unmatched_subjects = profiles.keys() ^ subjects.keys()
    if unmatched_subjects:
        raise ValueError(f"Check roster screening for: {sorted(unmatched_subjects)}")

    matched_profiles = [row for row in snapshot if row["roster_card"].strip()]
    for field in ("roster_card", "profile_url"):
        require_unique(matched_profiles, field)
    for row in snapshot:
        if not row["roster_card"].strip():
            fields = (*CARD_FIELDS, *EVIDENCE_FIELDS.values())
            if any(row[field].strip() for field in fields):
                raise ValueError(f"Roster card number missing for {row['player']}")
            continue
        if not 1 <= int(row["roster_card"]) <= 26:
            raise ValueError(f"Invalid roster card for {row['player']}")
        if any(not row[field].strip() for field in CARD_FIELDS):
            raise ValueError(f"Incomplete card or profile URL for {row['player']}")
        if not row["profile_url"].startswith("https://www.ussoccer.com/players/"):
            raise ValueError(f"Unexpected profile URL for {row['player']}")

    results = []
    for player, account_ids in sorted(subjects.items()):
        profile = profiles[player]
        matched = bool(profile["roster_card"])
        row = {
            "player": player,
            "account_ids": "|".join(sorted(account_ids)),
            "status": "matched" if matched else "not_on_roster",
            "roster_date": ROSTER_DATE,
            "accessed_date": ACCESSED_DATE,
            "roster_url": ROSTER_URL,
        }
        for field in CARD_FIELDS:
            row[field] = profile[field] if matched else ""
        for topic, evidence_field in EVIDENCE_FIELDS.items():
            evidence = profile[evidence_field].strip() if matched else ""
            row[f"card_{topic}"] = "not_stated" if matched else "not_applicable"
            row[f"profile_{topic}"] = (
                ("stated" if evidence else "not_stated") if matched else "not_applicable"
            )
            row[evidence_field] = evidence
        results.append(row)
    return results


def summary(accounts, audit):
    matched = [row for row in audit if row["status"] == "matched"]
    unlisted = [row["player"] for row in audit if row["status"] == "not_on_roster"]
    excluded = [row["item_id"] for row in accounts if row["subject"] in GROUP_SUBJECTS]
    matched_accounts = sum(len(row["account_ids"].split("|")) for row in matched)
    origins = Counter(row["provenance"] for row in accounts)
    access = Counter(row["passage_access"] for row in accounts)
    reviews = Counter(row["review_status"] for row in accounts)
    lines = [
        "# Audit summary",
        "",
        "Regenerate this report with `python check.py`.",
        "",
        f"- **Media accounts:** {len(accounts)} ({origins['institutional']} institutional, "
        f"{origins['independent']} independent).",
        f"- **Passage access recorded in the media data:** {access['publisher page']} publisher-page "
        f"checks and {access['indexed publisher text']} indexed-text checks.",
        f"- **Provisional media classifications:** {reviews['provisional']}/{len(accounts)}.",
        f"- **Roster matches:** {len(matched)}/{len(audit)} individually named players, "
        f"covering {matched_accounts} media accounts.",
        f"- **Named players absent from this roster:** {', '.join(unlisted) or 'None'}.",
        f"- **Group accounts excluded from the player join:** {', '.join(excluded) or 'None'}.",
        "",
        "Counts below use linked players as the denominator. An omission describes the inspected format.",
        "",
        "| Detail stated explicitly | Roster cards | Linked bios |",
        "| --- | ---: | ---: |",
    ]
    for topic, label in LABELS.items():
        card_total = sum(row[f"card_{topic}"] == "stated" for row in matched)
        profile_total = sum(row[f"profile_{topic}"] == "stated" for row in matched)
        lines.append(f"| {label} | {card_total}/{len(matched)} | {profile_total}/{len(matched)} |")
    return "\n".join(lines) + "\n"


def main():
    accounts = read("accounts.csv")
    validate_accounts(accounts, read("audit.csv"))
    audit = join_profiles(accounts, read("audit_snapshot.csv"))
    with (ROOT / "profile_audit.csv").open("w", encoding="utf-8", newline="") as target:
        writer = csv.DictWriter(target, fieldnames=list(audit[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(audit)
    report = summary(accounts, audit)
    with (ROOT / "audit_summary.md").open("w", encoding="utf-8", newline="\n") as target:
        target.write(report)
    print(report, end="")


if __name__ == "__main__":
    main()
