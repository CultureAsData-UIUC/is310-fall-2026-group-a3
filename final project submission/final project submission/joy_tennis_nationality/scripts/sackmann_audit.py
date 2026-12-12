"""Full Sackmann audit: where do the country codes in the match rows come from?

Builds on audit_preview.py (which only looked at the 10 sample players) and
asks four questions of the whole 2008 to 2026 main-draw singles files:

  1. Does a player's winner_ioc/loser_ioc ever change over time? For whom?
  2. When it changes, does the change happen inside a season file or only
     between season files? (A change that only ever happens at a file
     boundary fits files built per season from a player table. A change in
     the middle of a file would fit per-match recording.)
  3. Do match-row codes disagree with the single code in the players file?
  4. Are the values IOC-style or ISO 3166 alpha-3? Checked only on pairs
     where the two systems differ and we are sure of both codes.

For the 10 sample players it also lines each match appearance up against
data/representation_events.csv, so a code can be compared with what the
player actually competed as on that date (including no flag).

Source: Aneeshers/tennis-sackmann-archive at the commit in
sackmann_raw/MIRROR_COMMIT.txt. Files must already be in sackmann_raw/
(run `python scripts/audit_preview.py --download` once).

Run from the joy_tennis_nationality folder:
    python scripts/sackmann_audit.py

Outputs (all in data/):
    audit_summary_counts.csv          headline numbers, one metric per row
    audit_code_changes_all.csv        every player whose match-row code changes
    audit_players_file_disagreements.csv  match-row code != players file code
    audit_code_timeline.csv           sample players x season file x code
    audit_sample_vs_representation.csv    sample appearances vs representation_events
    audit_code_system_check.csv       IOC vs ISO alpha-3 pairs
    audit_distinct_codes.csv          every distinct code with counts
"""

import csv
import re
from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parent.parent
RAW = BASE / "sackmann_raw"
DATA = BASE / "data"
YEARS = range(2008, 2027)

# Pairs where the IOC code and the ISO 3166-1 alpha-3 code differ.
# Only pairs we are certain of are listed. Lebanon (LIB/LBN) is left out on
# purpose: both values show up in the data and we did not verify the IOC history.
IOC_ISO_PAIRS = [
    ("GER", "DEU", "Germany"), ("SUI", "CHE", "Switzerland"), ("NED", "NLD", "Netherlands"),
    ("CRO", "HRV", "Croatia"), ("DEN", "DNK", "Denmark"), ("POR", "PRT", "Portugal"),
    ("RSA", "ZAF", "South Africa"), ("GRE", "GRC", "Greece"), ("BUL", "BGR", "Bulgaria"),
    ("CHI", "CHL", "Chile"), ("SLO", "SVN", "Slovenia"), ("LAT", "LVA", "Latvia"),
    ("PAR", "PRY", "Paraguay"), ("TPE", "TWN", "Chinese Taipei / Taiwan"),
    ("INA", "IDN", "Indonesia"), ("MAS", "MYS", "Malaysia"), ("PHI", "PHL", "Philippines"),
    ("URU", "URY", "Uruguay"), ("IRI", "IRN", "Iran"), ("UAE", "ARE", "United Arab Emirates"),
    ("KSA", "SAU", "Saudi Arabia"), ("CRC", "CRI", "Costa Rica"), ("ESA", "SLV", "El Salvador"),
    ("TOG", "TGO", "Togo"), ("NGR", "NGA", "Nigeria"), ("ALG", "DZA", "Algeria"),
    ("VIE", "VNM", "Vietnam"), ("ZIM", "ZWE", "Zimbabwe"), ("GUA", "GTM", "Guatemala"),
    ("BAH", "BHS", "Bahamas"), ("BAR", "BRB", "Barbados"), ("MAD", "MDG", "Madagascar"),
    ("MRI", "MUS", "Mauritius"), ("HAI", "HTI", "Haiti"),
]

SAMPLE = {  # canonical name -> (tour, Sackmann player_id from data/audit_match_log.csv)
    "Elena Rybakina": ("wta", "214981"), "Alexander Bublik": ("atp", "122330"),
    "Yulia Putintseva": ("wta", "201709"), "Mikhail Kukushkin": ("atp", "105062"),
    "Andrey Golubev": ("atp", "104979"), "Alexander Shevchenko": ("atp", "207686"),
    "Daria Kasatkina": ("wta", "214082"), "Natela Dzalamidze": ("wta", "202667"),
    "Andrey Rublev": ("atp", "126094"), "Aryna Sabalenka": ("wta", "214544"),
}


def load(tour):
    players = pd.read_csv(RAW / tour / f"{tour}_players.csv", dtype=str)
    frames = []
    for y in YEARS:
        path = RAW / tour / f"{tour}_matches_{y}.csv"
        if path.exists():
            m = pd.read_csv(path, dtype=str, usecols=["tourney_date", "tourney_name", "winner_id",
                                                       "winner_name", "winner_ioc", "loser_id",
                                                       "loser_name", "loser_ioc"])
            m["file_year"] = y
            frames.append(m)
    m = pd.concat(frames, ignore_index=True)
    cols = ["file_year", "tourney_date", "tourney_name", "pid", "name", "ioc"]
    apps = pd.concat([
        m[["file_year", "tourney_date", "tourney_name", "winner_id", "winner_name", "winner_ioc"]].set_axis(cols, axis=1),
        m[["file_year", "tourney_date", "tourney_name", "loser_id", "loser_name", "loser_ioc"]].set_axis(cols, axis=1),
    ], ignore_index=True)
    apps["ioc"] = apps["ioc"].fillna("(blank)")
    apps["tour"] = tour
    apps["players_file_ioc"] = apps["pid"].map(players.set_index("player_id")["ioc"])
    return players, m, apps


def date_window(s):
    """'2018' -> (20180101, 20181231); '2024-01' -> month; full date -> that day. 'unclear' -> None."""
    if re.fullmatch(r"\d{4}", s):
        return int(s + "0101"), int(s + "1231")
    if re.fullmatch(r"\d{4}-\d{2}", s):
        y, mo = s.split("-")
        end = (pd.Timestamp(int(y), int(mo), 1) + pd.offsets.MonthEnd(0)).strftime("%Y%m%d")
        return int(y + mo + "01"), int(end)
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", s):
        d = int(s.replace("-", ""))
        return d, d
    return None


def expected_representation(events, tdate):
    """What the player competed as on tourney_date, per representation_events.csv.
    Uses effective_date, or announcement_date when effective_date is unclear.
    Returns a code, 'no_flag', or 'ambiguous: A or B' when the date falls inside
    the precision window of a year-only or month-only date."""
    current = events[0]["representation_before"]
    for e in events:
        win = date_window(e["effective_date"]) or date_window(e["announcement_date"])
        if win is None:
            return f"unclear: {e['representation_before']} or {e['representation_after']}"
        start, end = win
        if tdate < start:
            return current
        if tdate <= end:
            return f"ambiguous: {e['representation_before']} or {e['representation_after']}"
        current = e["representation_after"]
    return current


def main():
    loaded = {t: load(t) for t in ("atp", "wta")}
    apps = pd.concat([loaded[t][2] for t in loaded], ignore_index=True)
    summary = []

    def add(metric, value, note=""):
        summary.append({"metric": metric, "value": value, "note": note})

    for t in ("atp", "wta"):
        players, m, a = loaded[t]
        add(f"{t}_match_rows", len(m), "main-draw singles rows, files 2008 to 2026")
        add(f"{t}_player_appearances", len(a), "one per winner or loser slot")
        add(f"{t}_distinct_players", a["pid"].nunique())
        add(f"{t}_blank_ioc_appearances", int((a["ioc"] == "(blank)").sum()))
        add(f"{t}_appearances_in_file_of_other_year", int((a["tourney_date"].str[:4].astype(int) != a["file_year"]).sum()),
            "tourney_date year differs from the file it sits in (late December starts filed with the next season)")
        add(f"{t}_last_tourney_date", a["tourney_date"].max())

    # 1 and 2: code changes across all players, and where they happen
    seg_rows = []
    multi = apps.groupby(["tour", "pid"])["ioc"].nunique()
    multi = multi[multi > 1].index
    for tour, pid in multi:
        a = apps[(apps["tour"] == tour) & (apps["pid"] == pid)]
        files_with_two = int((a.groupby("file_year")["ioc"].nunique() > 1).sum())
        seg = a.groupby("ioc").agg(first=("tourney_date", "min"), last=("tourney_date", "max"),
                                   n=("ioc", "size"), first_file=("file_year", "min"),
                                   last_file=("file_year", "max")).sort_values("first")
        for order, (code, r) in enumerate(seg.iterrows(), 1):
            seg_rows.append({
                "tour": tour, "player_id": pid, "name": a["name"].iloc[0],
                "players_file_ioc": a["players_file_ioc"].iloc[0], "segment": order, "match_ioc": code,
                "appearances": r["n"], "first_tourney_date": r["first"], "last_tourney_date": r["last"],
                "first_file": r["first_file"], "last_file": r["last_file"],
                "season_files_with_two_codes": files_with_two,
            })
    seg_df = pd.DataFrame(seg_rows)
    seg_df.to_csv(DATA / "audit_code_changes_all.csv", index=False)
    n_multi = len(multi)
    add("players_with_more_than_one_match_code", n_multi, "atp and wta combined")
    for t in ("atp", "wta"):
        add(f"{t}_players_with_more_than_one_match_code", sum(1 for x in multi if x[0] == t))
    add("season_files_where_one_player_has_two_codes",
        int(seg_df.drop_duplicates(["tour", "player_id"])["season_files_with_two_codes"].sum()) if n_multi else 0,
        "0 means every change lines up with a file boundary")
    changes_24_25 = 0
    for _, g in seg_df.groupby(["tour", "player_id"]) if n_multi else []:
        g = g.sort_values("segment")
        for prev, nxt in zip(g.itertuples(), g.iloc[1:].itertuples()):
            changes_24_25 += int(prev.last_file == 2024 and nxt.first_file == 2025)
    add("code_changes_between_2024_and_2025_files", changes_24_25)

    # 3: disagreement with the players file
    dis = apps[apps["ioc"] != apps["players_file_ioc"]]
    dis_g = dis.groupby(["tour", "pid", "name", "ioc", "players_file_ioc"]).agg(
        appearances=("ioc", "size"), first_tourney_date=("tourney_date", "min"),
        last_tourney_date=("tourney_date", "max")).reset_index().rename(
        columns={"pid": "player_id", "ioc": "match_ioc"})
    dis_g.to_csv(DATA / "audit_players_file_disagreements.csv", index=False)
    add("appearances_disagreeing_with_players_file", len(dis))
    add("players_disagreeing_with_players_file", dis[["tour", "pid"]].drop_duplicates().shape[0])

    # 4: code system
    sys_rows = []
    pf_all = pd.concat([loaded[t][0].assign(tour=t) for t in loaded])
    for ioc, iso, country in IOC_ISO_PAIRS:
        for code, system in ((ioc, "IOC"), (iso, "ISO alpha-3")):
            sys_rows.append({
                "country": country, "code": code, "system": system,
                "match_appearances": int((apps["ioc"] == code).sum()),
                "match_players": apps.loc[apps["ioc"] == code, ["tour", "pid"]].drop_duplicates().shape[0],
                "players_file_rows": int((pf_all["ioc"] == code).sum()),
            })
    sys_df = pd.DataFrame(sys_rows)
    sys_df.to_csv(DATA / "audit_code_system_check.csv", index=False)
    ioc_apps = sys_df.loc[sys_df.system == "IOC", "match_appearances"].sum()
    iso_apps = sys_df.loc[sys_df.system == "ISO alpha-3", "match_appearances"].sum()
    add("pairs_checked", len(IOC_ISO_PAIRS))
    add("match_appearances_with_ioc_side_of_pair", int(ioc_apps))
    add("match_appearances_with_iso_side_of_pair", int(iso_apps))
    add("players_file_rows_with_ioc_side_of_pair", int(sys_df.loc[sys_df.system == "IOC", "players_file_rows"].sum()))
    add("players_file_rows_with_iso_side_of_pair", int(sys_df.loc[sys_df.system == "ISO alpha-3", "players_file_rows"].sum()))

    dc = apps.groupby(["tour", "ioc"]).agg(match_appearances=("ioc", "size"),
                                           match_players=("pid", "nunique")).reset_index()
    pfc = pf_all.groupby(["tour", "ioc"]).size().rename("players_file_rows").reset_index()
    dc = dc.merge(pfc, on=["tour", "ioc"], how="left").fillna({"players_file_rows": 0})
    dc["players_file_rows"] = dc["players_file_rows"].astype(int)
    dc.rename(columns={"ioc": "code"}).to_csv(DATA / "audit_distinct_codes.csv", index=False)
    for t in ("atp", "wta"):
        add(f"{t}_distinct_match_codes", int((dc["tour"] == t).sum()))
    add("distinct_match_codes_both_tours", dc["ioc"].nunique())

    # sample players: season timeline and comparison with representation_events
    with (DATA / "representation_events.csv").open(encoding="utf-8") as f:
        ev_rows = list(csv.DictReader(f))
    timeline, compare = [], []
    for name, (tour, pid) in SAMPLE.items():
        a = apps[(apps["tour"] == tour) & (apps["pid"] == pid)].copy()
        if a.empty:
            timeline.append({"player": name, "tour": tour, "sackmann_id": pid, "file_year": "", "match_ioc": "",
                             "appearances": 0, "first_tourney_date": "", "last_tourney_date": ""})
            continue
        for (fy, code), g in a.groupby(["file_year", "ioc"]):
            timeline.append({"player": name, "tour": tour, "sackmann_id": pid, "file_year": fy, "match_ioc": code,
                             "appearances": len(g), "first_tourney_date": g["tourney_date"].min(),
                             "last_tourney_date": g["tourney_date"].max()})
        events = sorted((e for e in ev_rows if e["player_id"] == name), key=lambda e: int(e["sequence"]))
        a["expected"] = a["tourney_date"].astype(int).map(lambda d: expected_representation(events, d))
        for (exp, code), g in a.groupby(["expected", "ioc"]):
            if exp.startswith(("ambiguous", "unclear")):
                agrees = "unclear"
            elif exp == "no_flag":
                agrees = "no"
            else:
                agrees = "yes" if exp == code else "no"
            compare.append({"player": name, "expected_representation": exp, "match_ioc": code,
                            "appearances": len(g), "first_tourney_date": g["tourney_date"].min(),
                            "last_tourney_date": g["tourney_date"].max(), "code_matches_representation": agrees})
    pd.DataFrame(timeline).to_csv(DATA / "audit_code_timeline.csv", index=False)
    cmp_df = pd.DataFrame(compare).sort_values(["player", "first_tourney_date"])
    cmp_df.to_csv(DATA / "audit_sample_vs_representation.csv", index=False)
    for k in ("yes", "no", "unclear"):
        add(f"sample_appearances_code_matches_representation_{k}",
            int(cmp_df.loc[cmp_df["code_matches_representation"] == k, "appearances"].sum()))
    add("sample_appearances_no_flag_but_coded",
        int(cmp_df.loc[cmp_df["expected_representation"] == "no_flag", "appearances"].sum()),
        "appearances while the player competed without a flag; Sackmann has no code for that")

    pd.DataFrame(summary).to_csv(DATA / "audit_summary_counts.csv", index=False)
    for r in summary:
        print(f"{r['metric']}: {r['value']}")


if __name__ == "__main__":
    main()
