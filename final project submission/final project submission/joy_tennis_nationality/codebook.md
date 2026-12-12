# Codebook

DRAFT for Joy to edit. The examples below come from real items in the dataset, paraphrased. All 75 codes were approved by Joy on 2026-11-01.

## Dataset fields (`data/tennis_nationality_dataset.csv`)

| Field | What goes in it | Rule |
|---|---|---|
| `item_id` | TEN001, TEN002... | Unique and fixed once assigned (stored in `coding_suggestions.csv`). A cut item leaves a gap, e.g. TEN033 and TEN045 |
| `player_id` | Canonical Latin name, e.g. Elena Rybakina | Matches `players.csv`. Group and count by this |
| `player` | Player name as written in the source | Cyrillic stays Cyrillic (e.g. Елена Рыбакина). `check_dataset.py` checks it matches `player_id` |
| `from_nation`, `to_nation` | IOC-style code from the list below, or `NEUTRAL` (to_nation only) | Copied from `players.csv`, never typed per row. A shorthand only: the real sequence of changes, dates and legal status is in `data/representation_events.csv` |
| `switch_year` | Year of the switch | From `players.csv`, blank if not verified |
| `outlet` | Publication name | Wire services noted in brackets, e.g. NBC New York (AP) |
| `outlet_country` | Two-letter country of the outlet | Where the outlet is based. Exile outlets go by base city (Meduza = LV, The Moscow Times = NL) |
| `url` | Original URL | Must be a full http(s) URL, no duplicates |
| `pub_date` | YYYY-MM-DD | From page metadata. Blank if missing or clearly wrong (see `uncertainty_note`) |
| `access_date` | YYYY-MM-DD | Date `snapshot.py` fetched it |
| `item_type` | `article`, `interview`, `statement`, `profile` | Interview = the piece is mainly the player's answers. Profile = background or explainer piece |
| `language` | ISO 639-1 code | Language of the original text |
| `snapshot_sha256` | Hash of the extracted text | Proves which version of the text was coded |
| `evidence_note` | Short paraphrase plus at most one quote under 15 words | Copyright rule, `check_dataset.py` enforces it. The quote is labeled with its speaker, e.g. `Quote (player):` or `Quote (outlet headline):`. Non-English quotes get an English translation in brackets after them |
| `frame_primary` | Main frame, from the list below | Required |
| `frame_secondary` | Second frame or blank | Can't repeat the primary |
| `identities_mentioned` | Pipe separated: `birthplace`, `citizenship`, `residence`, `training_base`, `federation`, `heritage` | Only ones the item actually mentions |
| `money_mentioned` | `yes` / `no` | Any money: federation funding, prize money, earnings |
| `player_voice` | `yes` / `no` | Yes if the player's own words appear directly, spoken or written (press conference, Instagram post, a message on a camera lens). Paraphrase alone is no |
| `keyword_flags` | Frames whose keyword lists hit 2+ times | Automatic, from `precode.py`. A pointer, not a code |
| `uncertainty_note` | Free text | Starts with "AI draft, approved by Joy" plus the date. Explains `other`, blank dates, shared items |
| `reviewed_by` | Reviewer's name | Blank until Joy reviews. Filled only from Joy's review |

### Identity definitions

- **birthplace**: where the player was born (Moscow, Volgograd, Tolyatti...)
- **citizenship**: passport, citizenship or "sporting citizenship"
- **residence**: where they live now or have lived (Vienna, Miami, "doesn't live anywhere")
- **training_base**: where they train or trained (Bra in Italy, Tbilisi, Slovakia and Dubai, Russian tennis school)
- **federation**: a national federation or the tours (KTF, Tennis Australia, RTF, WTA, ITF)
- **heritage**: family origin or roots (Dzalamidze's Georgian father, "respect my roots")

## Frames

Two frames max per item. If nothing fits, use `other` and say why in `uncertainty_note`.

| Code | Meaning | Example from the data |
|---|---|---|
| `opportunity_funding` | Switch framed around federation recruitment and support: money, coaching, facilities, or a federation reaching out | **TEN027** (Zakon.kz, Kukushkin): he says even as a top Russian junior he got no support or sponsors and had to scrape to save money, and the piece says that pushed him to Kazakhstan in 2008. |
| `pragmatic_career` | Switch framed as a rational career move | **TEN058** (Sports.ru, Dzalamidze): she says at 29 with a career best ranking her prospects are much better in Georgia. |
| `loyalty_betrayal` | Switch framed as abandoning a nation or not belonging | **TEN050** (Meduza, Kasatkina): an exiled outlet reports she was branded a traitor back home after joining Team Australia. |
| `politics_war` | Sanctions, war, neutral status, political pressure | **TEN070** (Free Malaysia Today, Sabalenka): she won't comment on the war after a Ukrainian opponent skips the handshake, and Lukashenko is said to have claimed her win despite the neutral flag. |
| `belonging_homecoming` | New nation framed as real home or identity. For neutral players with no new nation, the origin nation they want to represent (e.g. Sabalenka wanting the Belarus flag back) | **TEN022** (Nur.kz, Putintseva): after a 2026 Australian Open win she thanks Kazakh fans and says she feels Kazakh. |
| `flag_of_convenience` | Nationality framed as purchased or nominal | **TEN023** (Philstar, Kukushkin): a 2008 Davis Cup preview says two Russians changed citizenship just to become eligible for Kazakhstan. |
| `national_claiming` | Old or home country claiming the player anyway | **TEN004** (NBC New York via AP, Rybakina): the Russian federation head calls the new Wimbledon champion "our product" of Russian training. |
| `multiple_identity` | Player framed as belonging to several places at once | **TEN031** (Tennishead, Golubev): profile where he calls himself a citizen of the world (Russia, Italy, Kazakhstan). |
| `other` | None of the above. Explain in `uncertainty_note` | **TEN034** (Tennishead, Golubev): Hamburg 2010 match report where his Russian birth is just background. |

Item numbers above match the current build. If `precode.py` reorders rows, check them again.

## Coding rules we used

1. Code the item's framing, not the player's real reasons. If an outlet calls a move "to avoid the ban", that's `flag_of_convenience` even if the player says it was for the Olympics.
2. When a frame comes from someone other than the outlet or player (an interviewer's question, a rival federation, a fan), still code it but say who in `uncertainty_note`.
3. Items that cover several players get filed under the player who is quoted or most central. The others are named in `uncertainty_note`.
4. A neutral player is "switching" only in the sense the tours took the flag away. Items about them almost always land in `politics_war`, which is expected.

## Codebook changes (decided 2026-10-28)

The first reading pass kept hitting the same gaps, so after the full read these went in:

- **`national_claiming`** (added). Old or home country claiming the player anyway: the Russian federation calling Rybakina "our product", Lukashenko saying everyone knows Sabalenka's country, Russian users calling Bublik theirs. 5 primary and 5 secondary codes.
- **`multiple_identity`** (added). Golubev ("citizen of the world"), Shevchenko (Rostov, Austria, Bratislava, Kazakhstan), Rybakina ("I don't live anywhere") and Dzalamidze ("two different parts" in her blood). 4 primary codes. This is the closest frame to the research question about what a single code hides.
- **`opportunity_funding` widened** to federation recruitment and support, so a federation reaching out (Tennis Australia to Kasatkina's agent, Kukushkin talking Bublik into the KTF) counts even with no money named.
- **No `safety_exile` code.** Kasatkina being unsafe in Russia as a gay war critic goes under `politics_war`, with a note. Only one player needed it.

`FRAMES` in `check_dataset.py` and the keyword lists in `precode.py` were updated to match.

## Representation and code provenance (added 2026-12-08)

The instructor feedback pointed out that `from_nation`, `to_nation` and `switch_year` make every case look like one clean legal change between two nationalities. They aren't. So the details now live in two new files. The old columns stay so nothing breaks. `check_dataset.py` checks every value below against these lists.

### Nation codes

| Value | What it means | Code system |
|---|---|---|
| `RUS`, `BLR`, `KAZ`, `AUS`, `GEO` | The national tennis federation or delegation a player competed for | IOC-style codes typed by Joy (`project_ioc_style`). These 5 happen to be the same in IOC and ISO 3166 alpha-3, so the sample alone can't tell the systems apart (see `audit.md`) |
| `NEUTRAL` | Competing without the name or flag of a country | Joy's own analytical label (`project_analytical`). No governing body issues it, and the 1 March 2022 joint statement doesn't use the word. It just says no name or flag |

### `players.csv` new column

| Field | Values |
|---|---|
| `case_type` | `federation_switch` (8 players) or `neutral_status` (Rublev, Sabalenka). The neutral cases are comparisons, not switchers |

### `data/representation_events.csv` (one row per representation change or status)

| Field | Values and rule |
|---|---|
| `event_id` | REP01, REP02... |
| `player_id` | Matches `players.csv` |
| `case_type` | Same as `players.csv` |
| `sequence` | 1, 2, 3 per player. The `representation_after` of one row has to equal the `representation_before` of the next |
| `representation_before`, `representation_after` | A nation code above, or `no_flag` (competing without name or flag) |
| `representation_change_type` | `federation_transfer` (moved to another national federation) or `flag_and_name_removed` (governing bodies took the flag away) |
| `initiated_by` | `player_and_new_federation` or `governing_bodies` |
| `legal_status` | The player's legal tie that goes with the new representation: `citizenship`, `dual_citizenship`, `permanent_residency`, `residence_permit`, `unchanged` (flag removed, citizenship didn't change) or `unclear` |
| `announcement_date`, `effective_date` | `YYYY`, `YYYY-MM`, `YYYY-MM-DD` or `unclear`. Precision is whatever the sources support, never guessed |
| `first_event_under_new_representation` | Event name with its source, or `unclear` |
| `evidence_level` | `official_statement` (a governing body document we read), `multiple_reports`, `single_report` or `unclear` |
| `status_source` | Item IDs, `players.csv` or a URL with the date we read it |
| `status_uncertainty` | Why anything is unclear, and where sources disagree. Required whenever a field says `unclear` |

Examples: Kasatkina has two rows, RUS to `no_flag` (March 2022, governing bodies) and then `no_flag` to AUS (announced 2025-03-29, `permanent_residency`, not citizenship). Rublev has one row, RUS to `no_flag`, `legal_status` `unchanged`.

### `data/code_crosswalk.csv` (where every country code field comes from)

One row per player per code field: `players.csv` `from_nation`, `players.csv` `to_nation` and the Sackmann players file `ioc`.

| Field | Values and rule |
|---|---|
| `source_code` | The value exactly as it is in the source. Never changed |
| `code_system` | `project_ioc_style`, `project_analytical` (only for `NEUTRAL`) or `sackmann_ioc_label` (Sackmann calls the column `ioc` but the README calls it `country_code`, and where the values come from isn't documented) |
| `code_authority` | Who made the value |
| `country_or_delegation` | Plain-language reading of the code |
| `representation_status` | `national_federation`, `no_flag` or `unclear`, for the period the value describes |
| `normalized_comparison_code` | The nation code we use to compare across sources. For a `no_flag` period it's the origin federation, so the flag status and the country stay in separate fields |
| `period`, `matches_representation`, `note` | What time the value covers, whether it matches `representation_events.csv` (yes/no) and why not |

### Where the code systems come from

- **ISO 3166** is a standard for representing country names. Its alpha-3 codes are things like DEU, CHE and NLD.
- **IOC codes** label National Olympic Committees and their delegations. Those codes are GER, SUI and NED, and they can cover teams that aren't countries.
- **Sports bodies** like the ITF use sporting codes that mostly follow the IOC.

The two systems overlap a lot but they aren't the same thing. The Sackmann audit found the values are almost all IOC-style, with a handful of ISO values mixed in (`audit.md`). We didn't read the IOC or ISO official lists themselves. That's a gap for the essay.
