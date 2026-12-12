# Beyond the country column: international NBA players in sports media

Drew Bowen · IS310 Culture as Data · Group A3 · Fall 2026

## Research question

How do NBA-affiliated and independent media sources portray international NBA players in relation to national identity, home-country connections, and global audiences? What does the NBA's own opening-night international-player roster data preserve or omit about those meanings?

The custom dataset contains 25 purposely selected English-language articles and public interview accounts. The independent audit compares the NBA's 2024–25 and 2025–26 opening-night tables for the seven individually named players in that corpus. The point is not to estimate NBA globalization or measure its cause, but to compare representations of belonging.

## Start here

| File | Purpose |
|---|---|
| [Data essay](data-essay.qmd) | Public-facing synthesis of custom data, audit, and scholarship |
| [Final media dataset](data/nba_media_final.csv) | 25 article-level records joining inherited metadata and Drew's documented November 19 review |
| [Inherited dataset](data/inherited_nba_media_dataset.csv) | Unchanged October input; provisional flags and original provenance |
| [Review log](reviews/nba_review_log.csv) | Unchanged November decisions and evidence notes |
| [Codebook](codebook.md) | Final schema, coding decisions, and reuse guidance |
| [Roster audit snapshot](data/roster_audit_snapshot.csv) | 14 selected player-season rows transcribed from two official tables |
| [Audit evidence](data/roster_audit.csv) and [player comparison](data/player_comparison.csv) | Generated audit rows, coverage and cross-season comparison |
| [Audit write-up](audit-summary.md) | Existing dataset provenance, method, results, and limits |
| [Notebook](analysis.ipynb) and [Python script](analysis.py) | Reproducible join, structural checks, counts, and visualization |
| [Quality report](reports/quality_report.json) | Generated checks and descriptive results |
| [Original plan](original_audit_plan.md) and [November reflection](november_reflection.md) | Preserved earlier work; audit direction and decisions developed since then |
| [References](references.md), [AI chat log](ai-chat-log.md) | Scholarly references, source documentation and assistance disclosure |

## Method: two transformations

1. **Media to working representation:** The inherited 25-record NBA strand of the group collection retains a URL, source date when shown, original producer, host, passage locator, access method, inspection scope, and a brief paraphrase. It does not retain entire copyrighted articles. Drew's documented November 19 review created a second working representation: updated evidence notes, access conditions and revision explanations. The original scope labels describe the October collection (23 excerpts and two article bodies), not an assertion that all articles were fully read in November.
2. **Working representation to structured dataset:** Drew's review selected one dominant cultural frame and one type of audience evidence for each article under explicit rules. Python validates permitted categories, unique records and matching IDs, and joins both inputs into one UTF-8 CSV while retaining the provisional fields with their distinct meanings. It counts 21 confirmations and four revisions without inventing prior exact categorical values, which the inputs do not supply.

The inherited selection window is January 1, 2017–October 22, 2026. Two FIBA sources (NBA004, NBA005) lack displayed publication dates in the snapshot; no unsupported date was inserted. The 25-record sample is the reviewed, purposefully selected NBA strand rather than a representative sample. Expanding without a comparable source review would undermine its traceability; the course's initial individual guideline suggests approximately 50–100 items, whereas the group's October plan allocated 25 to each strand (75 in the shared collection). This submission deliberately preserves the 25 individually reviewed NBA records; the smaller individual count should be acknowledged and, if required by the instructor, expanded through comparable source review. Do not treat that choice as a claim that this individual sample is statistically representative.

The existing audit departs from the earlier plan, which chiefly checked the custom dataset's internal review. Such validation is useful but does not answer how an external data source represents culture. Here the official NBA roster tables supply a separate, published structured representation; computation compares rows, not fans or identities. See [audit write-up](audit-summary.md).

## Reproduce

From this folder, use Python 3.12 (tested) and install the chart dependency:

```sh
python -m pip install -r requirements.txt
python analysis.py
```

To run the notebook, install JupyterLab (or use an existing Jupyter Python kernel) and open `analysis.ipynb` in this directory. Run all cells. The notebook invokes the same script, displays the generated tables and figures, and explains how to interpret them. The saved inputs allow an offline rerun; updates to the NBA webpages are not silently fetched. CSVs are UTF-8 and can be loaded with Python's csv module or pandas.

## Reuse, limits and authorship

Cite Drew Bowen, *Beyond the Country Column*, IS310 Fall 2026 Group A3, and cite the original media or roster source and relevant IDs when reusing evidence. The repository's [license and reuse policy](../../../LICENSE) governs project-owned material; original publishers retain rights to their own content. No article full text is redistributed. The NBA roster snapshot contains a minimal factual subset for classroom audit, not a republication of the entire list.

The self-documented November review remains student-verified as recorded in the original files. AI assisted with the final script, roster extraction, analysis and draft writing; the 14 new roster rows have been reviewed and verified by Drew. Structural validation is not independent editorial verification. Review the roster snapshot against the links and the draft essay against the records before submission. Do not treat AI extraction or generated draft as evidence of a student having done additional personal source review.
