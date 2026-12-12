# Audit: country codes in the Sackmann tennis data

DRAFT for Joy to edit. Every number here comes from `scripts/sackmann_audit.py` and is saved in `data/audit_*.csv`. The notebook (`notebooks/tennis_final_analysis.ipynb`) rebuilds the tables and charts from those files.

## Provenance

**What it is.** Jeff Sackmann's ATP and WTA match and player files (Tennis Abstract), the most used open tennis dataset. We audited the main-draw singles files for 2008 to 2026 plus the two players files.

**Which copy.** The original repos (`github.com/JeffSackmann/tennis_atp` and `tennis_wta`) returned 404 when we checked on 2026-10-28 (see `audit_plan.md`). So we used a data-only archival mirror, `github.com/Aneeshers/tennis-sackmann-archive`, pinned to commit `83733587353df8a41f2fd4f516147d5aa83f5a8d` (`sackmann_raw/MIRROR_COMMIT.txt`).

**Relationship to the originals.** When we downloaded it (Oct 2026, notes in `audit_plan.md`), the mirror said its ATP and WTA folders were copied from upstream commits made in June 2026 and that it keeps Sackmann's own READMEs. The ATP one is saved here as `sackmann_raw/atp/UPSTREAM_README.md`. We didn't save a WTA README. The mirror is a single commit, so we can't check its claim against upstream git history. The latest `tourney_date` in both tours is 2026-05-25, which fits a snapshot taken around June 2026.

**License.** The upstream README says the data is CC BY-NC-SA 4.0 by Jeff Sackmann / Tennis Abstract: attribution required, non-commercial use only, share alike. We redistribute no Sackmann files (`sackmann_raw/` is gitignored), only counts we computed from them.

**What the README says about the codes.** Two things matter here:

- It says the player file columns include `country_code`. The actual file header calls that column `ioc`. So even the docs and the file don't agree on what the field is.
- It says the match files include "a fair bit of redundancy with the biographical and ranking files": each row carries biographical columns for both players. Ranking and age are described as "as of tourney_date". The README doesn't say the same thing about the country column.

Nothing in the files says where the codes originally came from (the ATP, the WTA, the ITF or Sackmann's own cleanup).

## Method

1. Loaded all 38 main-draw files (19 ATP, 19 WTA, 2008 to 2026) and both players files. That's 53,172 ATP and 49,437 WTA match rows.
2. Turned every match into two player appearances (winner side and loser side), each with its `*_ioc` code, `tourney_date` and the file it sits in. 106,344 ATP and 98,874 WTA appearances, 0 with a blank code.
3. For every player, listed each distinct match-row code with its first and last `tourney_date`, its first and last season file and the number of season files where that player has two different codes (`audit_code_changes_all.csv`).
4. Compared every appearance's code with the single `ioc` value in the players file (`audit_players_file_disagreements.csv`).
5. Code system test. Picked 34 countries where the IOC code and the ISO 3166-1 alpha-3 code differ and we're sure of both (GER/DEU, SUI/CHE, NED/NLD, CRO/HRV, PAR/PRY, LAT/LVA and so on, listed in the script). Counted each side in match rows and the players files (`audit_code_system_check.csv`). Also listed all 136 distinct codes (`audit_distinct_codes.csv`).
6. For the 10 sample players, lined each appearance up with `data/representation_events.csv` to get what the player was actually competing as on that date (a federation or no flag). Year-only or month-only dates leave a window we mark `ambiguous` instead of guessing (`audit_sample_vs_representation.csv`, `audit_code_timeline.csv`).

## Findings

### 1. Codes almost never change inside a player's match history

- Only **7 players** out of 3,909 (1 of 1,985 ATP, 6 of 1,924 WTA) carry more than one code across 2008 to 2026.
- Those 7: Dustin Brown (GER then JAM), Arina Rodionova (RUS then AUS), Aliona Bolsova (MDA then ESP), Daria Kasatkina (RUS then AUS), Kamilla Rakhimova, Polina Kudermetova and Maria Timofeeva (all RUS then UZB).
- Every other player, including 9 of our 10, has one code from first match to last.

### 2. Every change happens between season files, never inside one

- **0 season files** contain two different codes for the same player.
- **4 of the 7 changes** happen exactly between the 2024 and 2025 files: Kasatkina, Rakhimova and Kudermetova all switch at tourney date 2024-12-30 (the first event filed in the 2025 file), Timofeeva at 2025-01-27.
- Kasatkina: RUS in 494 appearances (2014-10-13 to 2024-11-04, files 2014 to 2024), then AUS in 60 (2024-12-30 to 2026-05-25, files 2025 and 2026).

### 3. Codes run ahead of the actual switch

Compared with `representation_events.csv`:

- **Kasatkina:** 14 appearances from 2024-12-30 to 2025-02-17 are coded AUS while she was still playing without a flag. Her switch was announced on 2025-03-29. 5 more AUS appearances in March 2025 fall in the ambiguous window.
- **Shevchenko:** 36 appearances from 2022-07-25 to 2023-11-06 are coded KAZ while he was playing without a flag (switch January 2024). One fits with the Kazakh flag on the October 2022 Stockholm graphic (TEN042), but his whole 2022 and 2023 files say KAZ, including July 2022.
- **Putintseva:** 1 appearance at 2010-10-18 is coded KAZ, two years before her 2012 citizenship.
- **Rybakina:** 1 appearance at 2017-10-16 is coded KAZ (switch 2018).
- **Bublik:** 4 appearances from 2016-09-19 to 2016-10-17 are coded KAZ, before the reported November 2016 announcement.
- **Golubev:** 1 appearance at 2007-12-31 is coded KAZ. That event is filed in the 2008 file, so this one is probably just a year boundary thing.

### 4. Old codes stay put for some players

- Kasatkina's RUS rows in the 2014 to 2024 files were not updated to AUS.
- Same for the three RUS to UZB players.
- So the dataset isn't consistently "current code everywhere" either.

### 5. Neutral status doesn't exist in the data

Appearances while the player competed without a name or flag:

- Rublev: 299 coded RUS (2022-03-07 to 2026-05-25)
- Sabalenka: 296 coded BLR
- Kasatkina: 179 coded RUS and 14 coded AUS
- Shevchenko: 36 coded KAZ

That's **824 sample appearances** with a country code where the tours showed none. Across the sample:

- 2,976 appearances have a code that matches the representation events
- 831 don't
- 39 are unclear

### 6. Match rows vs the players file

- **676 appearances** for **8 players** disagree with the players file.
- 7 of those are the code changers above. Their old segment disagrees because the players file holds only the newest code.
- The 8th is Beatrise Zeltina: 2 appearances coded `LVA` while the players file says `LAT`. Same country in two different code systems.

### 7. Players file vs our sample

- **Dzalamidze:** still `RUS` in the WTA players file although she has represented Georgia since June 2022. She also has 0 main-draw singles appearances in 2008 to 2026, because she's mostly a doubles player. The mirror copy we downloaded has no doubles files, so this dataset basically can't see her.
- **Rublev and Sabalenka:** `RUS` and `BLR`, with no way to say they compete without a flag.

### 8. Code system: mostly IOC-style, with a few ISO values mixed in

- **Match rows.** Across the 34 checked pairs, 36,512 match appearances use the IOC side and only **6** use the ISO side: `LVA` 2 (Zeltina), `PRY` 2, `TGO` 2. There's no `DEU`, `CHE` or `NLD` anywhere in the match rows. Germany shows up as `GER` 10,351 times, Switzerland as `SUI` 4,271 times and the Netherlands as `NED` 2,527 times.
- **Players files.** 18,503 rows use the IOC side and 100 use the ISO side (for example DEU 15, PRY 19, TWN 16, CHL 12). Most of those players have no 2008 to 2026 main-draw match.
- **Other oddities:**
  - Both `LIB` and `LBN` show up for Lebanon. We didn't verify which is the current IOC code.
  - `AHO` shows up in 32 ATP appearances. We read it as Netherlands Antilles, a country that no longer exists, but didn't check that against an official list.
  - `POC` (11 appearances) and `NMI` (2) are codes we couldn't identify with confidence.
  - `UNK` (1 appearance) looks like a placeholder for unknown.

## What this implies (and what it can't settle)

**What the evidence supports:**

- The match-row codes are **not a record of what was shown at each match**. Kasatkina's January and February 2025 rows say AUS when she had no flag. Shevchenko's July 2022 rows say KAZ when he had no flag. Rublev's and Sabalenka's 2022 to 2026 rows show a country the tours had removed. No per-match recording at the time would produce those.
- The pattern fits **codes being assigned per season file, from a player table as it stood whenever that file was written or last rebuilt**:
  - Changes never split a file.
  - Four changes line up exactly with the 2024/2025 boundary.
  - A whole file takes the new code even for matches before the switch (Kasatkina 2025, Bublik 2016, Shevchenko 2022).
  - Older files that weren't rebuilt keep the old code (Kasatkina 2014 to 2024).
- The README's line about biographical "redundancy" with the player files points the same way, but it doesn't say this directly about country codes.
- **It isn't a simple join to today's players file either.** If it were, Kasatkina's 2014 to 2024 rows and Zeltina's rows would match the players file, and they don't.

**What it can't settle:**

- When each file was last regenerated. The mirror is one commit, so its git history is gone.
- Whether early pre-switch codes (Putintseva 2010, Rybakina 2017) came from a later rebuild of those files or from the source Sackmann pulled from.
- Whether ATP or WTA source pages themselves showed these codes at the time.
- Whether the current original repos (if they come back) look the same as this mirror.

So the safe wording is "an observed property of this mirror", not "Sackmann backdated codes on purpose".

## Limits

- **One mirror snapshot.** Not the original repos, and not checked against upstream history.
- **Main-draw singles only.** No qualifying, Challenger, ITF or doubles files were downloaded, which is why Dzalamidze is basically missing.
- **`tourney_date` is the tournament start date**, and late December starts sit in the next season's file (860 ATP and 876 WTA appearances). Dates near a switch can be off by a few days.
- **Representation dates are often only a year or a month** (see `representation_events.csv`). 39 sample appearances are left ambiguous instead of guessed.
- **The code system check only uses pairs we're certain of.** It shows the values are mostly IOC-style. It doesn't prove the IOC is the source.
- **The 7 code changers aren't a list of everyone who switched.** A player whose old files got rebuilt shows one code and looks like they never switched (like all 6 of our Kazakhstan players).
- **Official sources checked for dates:** only the 1 March 2022 joint statement (read 2026-12-07). Everything else in the representation events rests on news items and `players.csv`, and the evidence level is written on each row.
