# Tennis nationality switching (Joy's final project)

This is the final version of the tennis strand. The Milestone 2 version stays in [`Milestone 2/joy_tennis_nationality/`](../../../Milestone%202/joy_tennis_nationality/README.md) for provenance.

DRAFT for Joy to edit.

Part of Group A3's project on how sports become part of national and global culture through TV and digital media. This strand asks:

> How do media frame tennis players who switch national federations, and what does an official dataset's single country code hide about those identities?

Scope: 2008 to 2026, 10 players (6 Russian-born players who moved to Kazakhstan, Kasatkina to Australia, Dzalamidze to Georgia, and Rublev and Sabalenka as neutral athletes).

## Status

As of 2026-10-28:

- [x] `players.csv`: 10 players, each switch fact with a source URL. Shevchenko's year (2024) and Kasatkina's status (permanent residency, plays as AUS) decided 2026-10-28, see notes
- [x] 158 candidates found, 148 fetched, 133 snapshots ok
- [x] **75 items** in the dataset, 7 or 8 per player (2 near duplicates cut in review, IDs kept stable)
- [x] Keyword flags plus AI-drafted provisional codes for every item, checked again in a full read of every article (2026-10-28)
- [x] `check_dataset.py`: 0 structural problems, 0 rows missing review
- [x] Audit preview against Sackmann data (mirror, see `audit_plan.md`)
- [x] Joy reviewed the items, sent a fix list (applied 2026-10-28) and approved all 75 (2026-11-01)
- [x] Codebook changes: added `national_claiming` and `multiple_identity`, widened `opportunity_funding` (`codebook.md`)
- [x] References checked against publisher records and abstracts (2026-11-01)
- [ ] Joy reads the reflection once

Milestone 4 additions (2026-12-08, drafts for Joy to check):

- [x] `data/representation_events.csv` and `data/code_crosswalk.csv` separate representation, legal status and source codes. `players.csv` got a `case_type` column. All three are checked by `check_dataset.py` (0 structural problems)
- [x] Full Sackmann audit: `scripts/sackmann_audit.py` writes `data/audit_*.csv`, write-up in `audit.md`
- [x] `notebooks/tennis_final_analysis.ipynb` (executed, charts saved as HTML in `images/`)
- [x] `essay_evidence_pack.md` (bullets only, Joy writes the essay)
- [ ] Joy writes the data essay

## File map

| Path | What it is |
|---|---|
| `data/players.csv` | One row per player: from, to, switch year, the source that verifies it, notes on conflicts |
| `data/candidate_seed.csv` | Hand-built list of candidate URLs from web searches |
| `data/candidates.csv` | Seed list after dedupe, syndication and robots.txt checks, with status and reasons |
| `data/snapshot_log.csv` | Every fetch attempt: status, access date, SHA256, page metadata |
| `data/coding_suggestions.csv` | AI-drafted provisional codes and notes per selected item |
| `data/precode_flags.csv` | Keyword hit counts per frame per item |
| `data/tennis_nationality_dataset.csv` | **The dataset.** Schema in `codebook.md` |
| `data/audit_preview.csv` | Sackmann `ioc` codes per player per year |
| `data/audit_match_log.csv` | How each player name matched in the Sackmann players files |
| `data/representation_events.csv` | One row per representation change or status (federation transfer or flag removal), with legal status, dates and sources |
| `data/code_crosswalk.csv` | Where every country code field comes from: source code, code system, authority, comparison code |
| `data/audit_*.csv` (7 files) | Full Sackmann audit outputs from `sackmann_audit.py` (see `audit.md`) |
| `audit.md` | Full audit write-up: provenance, method, findings, limits |
| `notebooks/tennis_final_analysis.ipynb` | Tables and Altair charts for the essay |
| `images/` | Charts saved by the notebook (HTML) |
| `essay_evidence_pack.md` | Evidence bullets under the data essay template headings |
| `snapshots/` | Raw HTML and extracted text. **Gitignored**, stays on your laptop |
| `sackmann_raw/` | Downloaded Sackmann files. **Gitignored**, re-download with the script |
| `scripts/` | The six scripts below |
| `reports/collection_report.html` | Review cards, one per item (no article text, safe to commit) |
| `reports/quality_report.json` | Output of the checks |
| `reports/audit_preview_summary.md` | Auto-written summary of the audit preview |
| `codebook.md` | Fields, frames, examples |
| `collection_notes.md` | Sampling, inclusion and exclusion, both transformations, failures |
| `audit_plan.md` | Sackmann audit and connection plan, timeline to Dec 11 |
| `reflection.md` | Notes for the reflection (Joy writes the final version) |
| `references.md` | Scholarly sources |
| `ai-chat-log.md` | Log of AI-assisted steps (course requirement) |

## How to run

From the repo root, set up the environment once:

```bash
python3 -m venv .venv
.venv/bin/pip install requests beautifulsoup4 pandas trafilatura
```

Then from this folder (`final project submission/final project submission/joy_tennis_nationality/`), using the venv's Python:

```bash
python scripts/find_sources.py      # seed list -> data/candidates.csv (checks robots.txt, ~2 min)
python scripts/snapshot.py          # fetch pages -> snapshots/ + data/snapshot_log.csv (~6 min, skips ones already done)
python scripts/precode.py           # keyword flags + merge suggestions -> data/tennis_nationality_dataset.csv
python scripts/check_dataset.py     # checks -> reports/quality_report.json + reports/collection_report.html
python scripts/audit_preview.py --download   # first time only, fetches Sackmann files (~25 MB)
python scripts/audit_preview.py     # -> data/audit_preview.csv + reports/audit_preview_summary.md
python scripts/sackmann_audit.py    # full audit -> data/audit_*.csv (needs the files from --download)
```

To review: open `snapshots/collection_report_with_excerpts.html` (local, has article excerpts) or `reports/collection_report.html`. Mark each card confirm, change or cut, hit **Download review CSV**, then:

```bash
python scripts/check_dataset.py --apply-review ~/Downloads/review.csv
```

That fills `reviewed_by` for confirmed rows and lists the change and cut rows for you to fix by hand in the CSV.

`check_dataset.py` exits with code 1 while there are structural problems. Missing reviews alone don't make it fail, they're counted separately.

## Limits

- **Passing `check_dataset.py` means the file is structurally consistent, not that it's correct.** It checks formats, codebook values and duplicates. It can't tell whether a frame actually fits an article. Only reading can.
- All frame codes were drafted by AI. Joy approved all 75 on 2026-11-01, so `reviewed_by` is filled on every row.
- Keyword flags are crude regex counts in two main languages. They're a pointer, not a measurement.
- Search results depend on the search tool and date (2026-10-28). Another search on another day would turn up a different set.
- Russian-language items were read and paraphrased by the AI assistant. Joy should spot-check them with a translation tool.
- The Sackmann originals were offline when we checked, so the audit preview uses a mirror (details in `audit_plan.md`).
- Snapshots stay local because of copyright, so someone cloning the repo has to re-run `snapshot.py`. Pages may have changed, and the hash will show it.
