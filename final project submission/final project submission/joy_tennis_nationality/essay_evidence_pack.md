# Essay evidence pack

DRAFT for Joy. This is **not the essay**. It's bullet-point evidence sorted under the headings of the course data essay template (`data-essay-template.qmd`, fetched from the course site 2026-12-07). The instructor asked Joy to write the essay in Joy's own words, so there's no prose here. Word limit is about 1,500 words, hard max 1,750 (references, captions, tables and code don't count). The essay needs at least 2 concrete data examples, a methodological decision or failure, computational evidence, a limitation and at least 3 integrated citations.

Numbers come from `data/`, `audit.md` and `notebooks/tennis_final_analysis.ipynb`.

## Introduction

- Question from `README.md`: how do media frame tennis players who change national representation, and what does a dataset's single country code hide?
- Instructor flag: avoid "nationality switching" as a blanket term. The cases include federation transfers, residency vs citizenship and flags taken away by governing bodies.
- Two datasets:
  - Custom: 75 media items about 10 players (`data/tennis_nationality_dataset.csv`)
  - Audited: Sackmann ATP/WTA main-draw singles files 2008 to 2026, via a pinned mirror (`audit.md`)
- Sample shape: 8 `federation_switch` players (6 to KAZ, Kasatkina to AUS, Dzalamidze to GEO) and 2 `neutral_status` comparison cases (Rublev, Sabalenka). It's heavily shaped by one geopolitical context (Russia/Belarus, Kazakh recruitment, post-2022 flag removal), so claims should stay about these cases.

## Creating the Custom Dataset

- **Collection** (`collection_notes.md`):
  - 158 candidate URLs, 148 fetched, 133 ok snapshots
  - 77 items selected, 2 near duplicates cut, so 75 remain
- **Languages:** 48 en, 25 ru, 1 fr, 1 it
- **Outlet countries:** 22 countries (17 KZ, 10 US, 9 GB, 8 RU...)
- **Outlet position** (notebook section 4):
  - 48 items from elsewhere, 19 from the new country, 8 from the old country
  - Exile Russian outlets count by base city (Meduza = LV), so they're "elsewhere"
- **Transformations:** web page to snapshot (hash pinned) to structured row with 2 frames max. What gets lost is listed in `collection_notes.md`: layout, images, headline placement, tone.
- **Primary frames, all 75:**

  | Frame | Items |
  |---|---|
  | `politics_war` | 18 |
  | `opportunity_funding` | 16 |
  | `belonging_homecoming` | 11 |
  | `flag_of_convenience` | 9 |
  | `national_claiming` | 5 |
  | `pragmatic_career` | 5 |
  | `multiple_identity` | 4 |
  | `other` | 4 |
  | `loyalty_betrayal` | 3 |

- **By case type** (chart: `images/frames_by_case_type.html`):
  - neutral_status (16 items): 13 `politics_war`
  - federation_switch (59 items): 16 `opportunity_funding`, 10 `belonging_homecoming`, 9 `flag_of_convenience`, only 5 `politics_war`
- **Frames work at different analytical levels** (instructor point): `politics_war` is context, `opportunity_funding` is motive or resources, `loyalty_betrayal` is evaluation, `multiple_identity` is belonging.
- **Codebook pivots after the full read:** added `national_claiming` and `multiple_identity`, widened `opportunity_funding`, no `safety_exile` code (`codebook.md`).
- **New for the final:** `representation_events.csv` (13 events) and `code_crosswalk.csv` (30 rows) separate representation, legal status and source codes. The validator now checks a fixed code list instead of "any 3 capital letters".

### Example: straightforward classification

- **TEN022** (Nur.kz, KZ, ru, 2026-01-23, Putintseva): after an Australian Open win she thanks Kazakh fans and says she feels Kazakh.
- Coded `belonging_homecoming` + `opportunity_funding`, and the player's own words carry the frame.

### Example: classification changed after full reading

- **Scale:** the second pass changed 51 of 77 rows (`collection_notes.md`, `ai-chat-log.md`). The instructor called this important evidence about why polished AI codes still need review.
- **Caveat:** `coding_history.csv` only spells out the change for 7 rows whose old note says "after full read". The other changes aren't itemized there.
- **TEN002** (Dunya News / AFP, PK, Rybakina): first draft `pragmatic_career`, changed to `flag_of_convenience` after the full read because the subheading and the "sweeteners" line frame the switches as bought.
- **TEN059** (Business Recorder / AFP, Dzalamidze): `belonging_homecoming` dropped and recoded `multiple_identity`, because her own framing is being both Russian and Georgian.
- **TEN062** (AP, Rublev): the first note gave Ovechkin's lines to Rublev, which got caught and fixed in the full read.

### Example: same event, old-country vs new-country outlets

- **Putintseva podcast, Dec 2024:**
  - TEN017 (Sportmail.ru, RU): headline says Russia wouldn't let her train for free
  - TEN019 (OSN Media, RU): summary
  - TEN018 (Zakon.kz, KZ): she praises how Kazakhstan develops tennis
  - All three are `opportunity_funding` primary. The secondaries split: `belonging_homecoming` (TEN017, TEN018) and `pragmatic_career` (TEN019).
- **Kasatkina's switch, March to April 2025:**
  - Australian outlets (TEN046 AAP, TEN047 The Nightly): `belonging_homecoming`
  - Russian domestic portal (TEN052 Mail.ru): `belonging_homecoming`, reported flatly with her post quoted. The outlet calls it a change of citizenship, but the post it quotes is about permanent residency (TEN052 note, `players.csv`).
  - Exile Russian outlets (TEN050 Meduza, TEN051 Radio Svoboda): `loyalty_betrayal`, reporting how people back home called her a traitor
- All 3 `loyalty_betrayal` primaries come from exile Russian outlets (TEN050, TEN051, TEN069). That's an outlet-position pattern, but at n = 3 it's a pointer, not a measurement.

### Example: uncertain case

- **TEN042** (Kazakhstanskaya Pravda, KZ, 2022-10-19, Shevchenko): a procedural KTF statement that it got his request, after he played Stockholm under a Kazakh flag. Coded `other`.
- Links straight to the audit: his Sackmann rows say KAZ from July 2022, while `players.csv` and REP07 put the switch in January 2024.
- Other `other` items: TEN011, TEN029, TEN034 (nationality is just background).

## Auditing Existing Culture as Data

- **Provenance:** mirror `Aneeshers/tennis-sackmann-archive` at `83733587353df8a41f2fd4f516147d5aa83f5a8d`. Originals 404 on 2026-10-28. CC BY-NC-SA 4.0. The README calls the field `country_code` and the file header calls it `ioc`.
- **Scale:** 102,609 match rows, 205,218 appearances, 0 blank codes.
- **Core result:**
  - Only 7 players change code across 2008 to 2026
  - 0 season files contain two codes for one player
  - 4 of 7 changes sit exactly at the 2024/2025 file boundary
- **Kasatkina:** RUS 494 appearances (2014 to 2024 files), then AUS 60 (2025 and 2026 files). 14 of those AUS appearances (Jan to Feb 2025) came before her 2025-03-29 announcement, while she had no flag.
- **Shevchenko:** 36 KAZ appearances (July 2022 to Nov 2023) while he had no flag.
- **Neutral status has no code:** Rublev 299 RUS, Sabalenka 296 BLR, Kasatkina 179 RUS + 14 AUS, Shevchenko 36 KAZ. That's 824 sample appearances in total.
- **Sample vs representation events:** 2,976 match, 831 don't, 39 unclear (chart: `images/audit_code_vs_representation.html`).
- **Players file:** Dzalamidze still RUS. She has 0 main-draw singles appearances, so she's invisible to this dataset. 676 appearances for 8 players disagree with the players file.
- **Code system:** across 34 IOC/ISO pairs, 36,512 match appearances use the IOC side and 6 use the ISO side (LVA, PRY, TGO). No DEU, CHE or NLD in match rows. The players files have 100 ISO-side rows (DEU 15, PRY 19...).
- **Interpretation allowed by the evidence:** match codes aren't per-match records. They fit per-season files built from a player table at the time each file was written. They also aren't a simple join to today's players file.
- **Can't settle:** when files were rebuilt, or what the original source showed. Instructor wording to keep: "an observed property of the mirror".
- **Timeline chart:** `images/audit_code_timeline.html`

## What the Datasets Reveal Together

- The media items name birthplace, citizenship, residence, training base, federation and heritage (`identities_mentioned`). Sackmann holds one code per player per season file.
- Neutral status is all over the media (13 of 16 neutral-case items are `politics_war`) and completely absent from the codes (824 appearances).
- Kasatkina's permanent residency vs citizenship is visible in the items (`players.csv` note, TEN052 wording) and can't be expressed in either `to_nation` or Sackmann `ioc`.
- **The audit changed my own data:** `NEUTRAL` was recognized as my analytical label, not a source code. Source codes and comparison codes now sit in separate fields (`code_crosswalk.csv`). The 2022 flag removal became its own event for Kasatkina, Shevchenko and Dzalamidze.
- **Join:** player name to Sackmann id (all 10 exact, `audit_match_log.csv`). The time join uses `tourney_date` vs the event dates, with year/month precision windows marked ambiguous.

## Limits, Ethics, and Uncertainty

- **Sample:** 7 or 8 items per player supports exploratory comparison only. The outlet distribution is the shape of the collection, not of media attention. There are gaps in Georgian, Belarusian and Australian sources (2 AU items, 1 BY item, 0 Georgian-language).
- **Translations:** Russian items were read and paraphrased with AI help. They're machine-assisted and not checked by a fluent reader, so say so.
- **AI:** first-pass codes drafted by Claude, then 51 of 77 changed in the full read, then Joy approved all 75 on 2026-11-01 (`ai-chat-log.md`). The essay should name the decisions Joy made, like Shevchenko's switch year staying 2024 and Kasatkina coded AUS with a permanent residency note.
- **Dates:** only the 1 March 2022 joint statement was read as an official source. The other event dates are year or month precision from news items, and the `evidence_level` column shows which.
- **Audit:** one mirror, singles main draw only, no doubles.
- **Copyright:** snapshots stay local. Evidence notes are paraphrases with at most one quote under 15 words.
- **Code systems:** the IOC and ISO official lists weren't read directly.

## Conclusion

- Pieces to pull together:
  - one code per season file
  - neutral status invisible
  - codes running ahead of switches
  - legal status (citizenship vs residency) not encoded anywhere
- Same pattern in Mason's soccer strand: keep birthplace, hometown, club and eligibility separate (proposed group principle, `group-readme-draft.md`).

## Reproducibility and Reuse

- **Dataset:** `data/tennis_nationality_dataset.csv`, plus `data/players.csv`, `data/representation_events.csv` and `data/code_crosswalk.csv`
- **Validator:** `scripts/check_dataset.py` (0 structural problems on 2026-12-08)
- **Audit:** `scripts/sackmann_audit.py`, outputs in `data/audit_*.csv`, write-up in `audit.md`
- **Notebook:** `notebooks/tennis_final_analysis.ipynb`
- **License:**
  - Group repo license still to be chosen
  - Sackmann data is CC BY-NC-SA 4.0 and isn't redistributed here
  - Article text isn't redistributed (snapshots gitignored)

## Works Cited (already in `references.md`, plus data sources)

- Hutchins, B., & Rowe, D. (2012). *Sport beyond television: The internet, digital media and the rise of networked media sport.* Routledge. https://doi.org/10.4324/9780203120415
  - Use for: why the same switch story spreads across wire copies, national sites and blogs
- Jansen, J., Oonk, G., & Engbersen, G. (2018). Nationality swapping in the Olympic field: Towards the marketization of citizenship? *Citizenship Studies, 22*(5), 523–539. https://doi.org/10.1080/13621025.2018.1477921
  - Use for: pushback on "bought" framing (Dzalamidze, Golubev)
- Shachar, A. (2011). Picking winners: Olympic citizenship and the global race for talent. *Yale Law Journal, 120*(8), 2088–2139.
  - Use for: talent-for-citizenship trade, the Kazakh recruitment frames
- Sackmann, J. Tennis databases, files, and algorithms (tennis_atp, tennis_wta). Tennis Abstract. CC BY-NC-SA 4.0. Accessed via the mirror `Aneeshers/tennis-sackmann-archive`, commit `8373358735`.
- ATP, WTA, ITF and Grand Slams. (2022, March 1). Joint statement by the international governing bodies of tennis. https://www.atptour.com/-/media/sites/atp-tour/press/press-releases/joint-statement-by-the-international-governing-bodies-of-tennis-1-march-2022.pdf
- Possible gap (instructor): scholarship on media framing or tennis-specific national representation. Nothing has been added yet, so Joy can decide.
