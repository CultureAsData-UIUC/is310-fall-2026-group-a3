# Who gets a route to Europe?

Mason Le · IS310 Group A3

How do U.S. Soccer and independent reporting describe pathways available to players in the U.S. men's national-team pool? This project compares 25 sports-media accounts with U.S. Soccer's May 2026 World Cup roster cards and the player bios linked from them.

## Start here

| File | Contents |
| --- | --- |
| [Data essay](data-essay.qmd) | Draft for Milestone 4 with evidence, scholarly context, and reuse limits |
| [Presentation notes](presentation-notes.md) | Soccer example and GitHub demo for Milestone 3 |
| [Media accounts](accounts.csv) | One row per published article or interview |
| [Audit snapshot](audit_snapshot.csv) | Roster-card fields and sourced paraphrases from the linked bios inspected on December 5, 2026 |
| [Profile audit](profile_audit.csv) · [Summary](audit_summary.md) | Player-level comparison and aggregate counts generated from the saved inputs |
| [MLS transfer pilot](audit.csv) | Earlier transaction comparison for Brenden Aaronson |
| [Notebook](analysis.ipynb) · [Python script](check.py) | Reproduce the tables and check the inputs |
| [AI chat log](ai-chat-log.md) | AI assistance and review status |

## Media collection and transformations

The purposive sample consists of English-language accounts within the 2017–October 22, 2026 collection window. It includes articles on club moves, academy development, family relocation and national-team choice. Syndicated material counts once. `publisher` records the publication that carried the story and `originator` identifies whoever produced it. One account can discuss several people. Distinct accounts about the same event remain separate. For example, the three Aaronson articles describe different parts of one Philadelphia-to-Salzburg transition. Fourteen accounts are from U.S. Soccer and seven appeared in *The Guardian*, including an Associated Press story. The sample privileges these outlets and already visible national-team players.

1. **Published text to working notes.** The saved representation consists of the source URL, passage locator, access details and a paraphrase. The original collection notes are in `evidence_note`. The November pass used `basis` for updated passage paraphrases and recorded the inspection trail in `checked_url`, `passage_checked` and `passage_access`. The working notes live alongside their corresponding records in the CSV. SOC013, SOC023 and SOC025 rely on indexed publisher text for the November check. SOC019 uses the federation's alternate copy.
2. **Working notes to structured data.** `pathway` labels the process discussed and `frame` labels what the account emphasizes. A vertical bar separates multiple labels. `basis` explains why the tags fit a passage. A European destination alone is insufficient for a prestige label. If a passage simply discusses an overseas spell without identifying the type of move, use `development abroad`. Use `development commentary` for discussion without a particular move and `unclear` when the inspected passage gives insufficient evidence. The inherited fields `development`, `national_identity`, `audience_connection`, `competing_allegiance` and `movement` preserve the shared project's original scheme. The audit does not compute results from those fields.

`item_id` is the stable media record ID. `source_date` and `date_basis` describe publication or revision, and `accessed_date` is the collection date. `review_status` and `reviewer` document personal student validation. All 25 codes currently remain provisional. To record student review, reopen the passage, compare it with `basis`, check each assigned tag, revise evidence or code where warranted, and record the reviewer and status. Prioritize the three indexed excerpts. Keep uncertainty visible if the original remains inaccessible. The November notes and subsequent source checks may help locate passages.

## Profile audit method

U.S. Soccer published its [2026 World Cup roster guide](https://www.ussoccer.com/stories/2026/05/usmnt/meet-the-team-world-cup-roster) on May 26, 2026 to introduce the 26 selected players. Each card lists fields including place of birth, hometown and club, and links to a longer player page. The analysis uses only the ten players found by screening all 26 card headings against the 12 individually named media subjects. The audit preserves the two unmatched players. Three rows use group rather than individual subjects and are excluded. The snapshot also includes a row for each of the two players absent from the guide. Their roster card numbers, profile links, and evidence cells are blank by design. A media subject missing from the snapshot triggers a validation error. The snapshot records `Tim Weah` as used in the media data for the guide's `Timothy Weah`, and uses `Sergino Dest` for `Sergiño Dest`. This lets the script join normalized names without guessing.

The input records the card number, place of birth, hometown, roster club and linked bio URL. State names and punctuation were expanded for readability. Club names describe what the May roster listed. The longer player pages were inspected in December. Their prose can change and may reflect a later point in a player's career. Each observed detail has a short paraphrase and a locator naming the section. The card and bio are compared for the same topics.

| Topic | What counts as stated |
| --- | --- |
| Youth training | An explicitly identified youth academy, team, or organized training program |
| Club history | An earlier club or a movement between clubs |
| Family move | An explicit move with family or a move tied to a parent or family circumstance |
| Eligibility or passport | Explicit eligibility for an association, or passport/citizenship information relevant to club access or national-team participation |
| National-team choice or switch | Explicit decision between associations or a documented switch. A senior cap alone is insufficient. |

A blank evidence cell in the snapshot means the corresponding detail was not located in the inspected bio. `not_stated` in the output describes the format inspected. `not_applicable` means the player had no card in this specific guide, and the corresponding linked bio was outside the audit. The snapshot stores evidence paraphrases and normalizes selected facts. It omits social handles, photographs and measurements, which the audit does not use. The coder is comparing documents maintained by the federation, which also produced 14 of the media accounts. This is a comparison of formats within an institutional setting.

The original [MLS transfer pilot](audit.csv) matches three accounts to one transaction using the named player and both clubs. The league inventory gives January 1, 2021. Philadelphia's October 16 announcement specifies eligibility in January, corroborating the month. The two sources' dates describe different stages of the transfer.

## Reproduce and reuse

With Python 3 installed, open a terminal in this folder and run:

```sh
python check.py
```

The script checks unique account IDs and source URLs, key evidence fields, date formats, and transfer links. It recreates `profile_audit.csv` and `audit_summary.md` from the saved CSVs without network access or extra Python packages. It does not make editorial review decisions. To run the [notebook](analysis.ipynb), open it in Jupyter with a Python 3 kernel and select Run All. It uses the same script's validation and join. All CSV files are UTF-8 and intended for tabular tools or Python's `csv` module.

The tables contain original annotations, paraphrases and source links. The source publishers retain rights in their articles and imagery. Cite Mason Le, *Who Gets a Route to Europe?*, IS310 Fall 2026 Group A3, and name the relevant record IDs or audit date. Consult the repository for project licensing. Where reuse permissions are unspecified, seek permission before redistributing the dataset or any source material. Preserve provisional status and provenance in downstream copies.

## Mason's reflection, November 18

I agree with the coding overall. It was a bit hard to put numbers on things like opportunity and support. Take Aaronson going to Salzburg. A transfer record can tell me which club he joined and when, but the article also talks about how his mom wanted to help him settle in and couldn't travel with him. That detail matters to how I read the move, even if it doesn't fit neatly into one category. I tried my best to pick labels I could explain and keep enough of the story in each row so someone else could see why I read it that way.
