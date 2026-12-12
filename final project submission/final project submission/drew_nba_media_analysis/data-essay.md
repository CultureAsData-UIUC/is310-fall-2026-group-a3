# Beyond the country column

**How sports media and NBA roster data represent international players**  
Drew Bowen · IS310 Group A3 · December 2026

[Repository](https://github.com/CultureAsData-UIUC/is310-fall-2026-group-a3) · [Custom dataset](data/nba_media_final.csv) · [Roster audit](data/roster_audit.csv) · [Notebook](analysis.ipynb)

## Introduction

When Giannis Antetokounmpo is listed as an international NBA player from Greece, that description communicates something important about the league's international reach. But it tells us much less about how he relates to Greece, Nigeria, his family, or the community that follows him in Milwaukee. Those relationships are what interested me in the first place. As basketball moves across borders through television, news coverage and digital media, individual players become associated with many different communities. A country label can describe part of that story without capturing the entire experience.

My project asks how NBA-affiliated and independent media portray international players in relation to national identity, home-country connections, and global audiences. I compare a custom dataset of 25 media accounts with the NBA's international-player opening-night roster tables from 2024–25 and 2025–26. The comparison suggests that international participation and cultural belonging are not equivalent. Structured rosters are useful for identifying athletes and their teams, while media accounts make other dimensions of identity and audience connection visible. Neither is sufficient on its own.

Falcous and Maguire (2006) examine the production and portrayal of the NBA on British television, showing why the international circulation of sport raises questions about how it is represented locally. This perspective helped shift my question away from whether international players caused the league's growth and toward what sports media actually say about their identities. The distinction matters because the articles I collected are evidence of representation, not evidence of a causal relationship.

## Creating the custom dataset

The initial group dataset consisted of 75 sports-media records, with 25 each for soccer, basketball and Formula 1. I focused on the basketball strand, which contains 25 English-language articles and public interview accounts selected for their relevance to international NBA players. The inherited collection window is January 1, 2017, through October 22, 2026. Two FIBA entries have no displayed dates in the snapshot. The corpus centers on seven named players, including Giannis, Nikola Jokić, Luka Dončić, Shai Gilgeous-Alexander, Victor Wembanyama, Joel Embiid and Rui Hachimura. Two additional records focus on international players collectively.

The first transformation involved taking online articles and turning them into working notes. Instead of saving entire copyrighted articles, the initial collection recorded source links, attributed producers, dates, passage locators, and brief descriptions of relevant evidence. The original collection inspected 23 excerpts and two article bodies. On November 19, I reviewed the 25 records and created separate evidence notes documenting my interpretations. For example, NBA008 concerns Dončić's farewell to Dallas and the relationship he developed with supporters there. A source URL and contextual paraphrase preserve more of the meaning behind the label than a country name would.

The second transformation involved converting the notes into categories. Each row represents one article, not one player or one audience. I used one dominant `cultural_frame` per article and one `audience_evidence` category describing how the source supports its main audience-related claim. I distinguished the website hosting a story from the organization that originally produced it. An Associated Press article on NBA.com is therefore independent rather than institutional. The final sample includes nine institutional accounts and sixteen independent accounts.

This kind of categorization requires interpretation. Slater, Burch, and Zimmerman (2023) apply framing analysis to Basketball Africa League broadcast commentary, examining descriptors including nationality. Their work makes a useful methodological connection: the way a source describes athletes can carry cultural significance beyond basic player information. My categories likewise distinguish national representation from hometown pride, diaspora, overlapping belonging, celebrity, and commercial outreach. They do not measure how players truly identify themselves.

![Article counts by cultural frame and source provenance](figures/cultural_frames.png)

*Figure 1. One dominant cultural frame per article. Counts describe the selected sample, with different denominators for institutional and independent sources.*

The Python analysis joins the existing metadata and my November review log by article ID, checks uniqueness and allowed values, and generates frequency tables. National representation is the largest category, at seven of 25 records, followed by multiple belonging at five. Three independent items emphasize local heroes and two emphasize diaspora; none of the nine institutional items has either as its dominant frame. Institutional coverage includes three national-representation, two commercial-market, two global-celebrity, one multiple-belonging and one international-recognition record. These are patterns in my intentionally selected articles, not population estimates.

One important decision was to revise four AI-assisted interpretations instead of treating them as settled. NBA002, for instance, became multiple belonging because Giannis's connection to Greece and his family's citizenship carried more meaning than nationality alone. NBA025 became international recognition because a roster listing countries does not necessarily portray athletes as active representatives of those countries. I confirmed the other 21 interpretations. Preserving both the original notes and the review log matters: the initial group flags are not identical to my later categories, so a numerical confusion matrix of earlier and later labels would manufacture information that was not recorded.

## Auditing existing culture as data

The initial audit plan focused on checking the quality of my own coding. That was necessary, but it did not fully address how culture was already represented in existing data. To make the two approaches distinct, the final audit compares the NBA's official opening-night international-player tables for [2024–25](https://www.nba.com/news/2024-25-international-players-opening-night-rosters-official-release) and [2025–26](https://www.nba.com/news/2025-26-international-players-opening-night). The league announced totals of 125 and 135 international players respectively. These releases also appear in my media corpus as NBA024 and NBA025; their pre-existing roster rows are a separate representation from their accompanying articles.

With AI-assisted extraction, the audit located each of my seven named players in both tables and stored only those 14 player-season rows. Each row preserves the league's stated country, team, additional geographic tie if present, source link and locator. Python strips accents and standardizes case and spacing for the join, while retaining the original spelling, so Jokić matches Jokic without a guess based on nationality. Twenty-three article records connect to these players; the two collective roster articles remain in the media counts but are excluded from the person-level join.

| Published roster field | 2024–25 (7 players) | 2025–26 (7 players) |
|---|---:|---:|
| Country stated | 7 | 7 |
| NBA team stated | 7 | 7 |
| Additional tie stated | 3 | 3 |
| Ties cell blank | 4 | 4 |
| Separate citizenship, national-team, or audience field | 0 | 0 |

*Table 1. The audit concerns the seven focal players and the four-column roster format, not the full release's narrative or the league's entire player population.*

The extra ties column is valuable: both editions associate Giannis with Nigeria in addition to Greece, Wembanyama with the Democratic Republic of the Congo in addition to France, and Hachimura with Benin in addition to Japan. None of the seven country or extra-tie values changes across the two snapshots. The team differs only for Dončić, whose entry changes from Dallas to the Lakers. These categories describe the league's published classifications at opening night. A blank extra-tie cell is not proof that a player has no other affiliation.

## What the datasets reveal together

Embiid is a particularly useful example. In both tables the league lists Cameroon and leaves the additional geographical tie field empty. Yet my media record NBA019 describes his decision to represent the United States, and NBA020 discusses his relationship with Cameroon alongside other national-team possibilities. Both are coded multiple belonging. The discrepancy is not necessarily an error in the roster. Rather, a primary country column cannot express the difference between country of origin, citizenship, national-team eligibility, and a player's actual decision to play for a team. Likewise, Dončić's Slovenia label remains constant despite his change of NBA club and the community attachment discussed in NBA008.

The opposite can occur as well: Hachimura's additional tie to Benin appears in both rosters, but the articles NBA021–023 chiefly focus on Japanese media coverage and outreach. The roster thus makes one geographic connection visible that was not central to the selected reporting. Media accounts and structured data both select what matters for their purposes.

Hutchins and Rowe (2012) describe a changing sports-media environment in which the internet and mobile and other digital channels diversify the production and consumption of sport. This context also explains why I separated types of audience evidence. An organization promoting its market, a reporter observing a celebration, and a fan explaining their connection all offer different kinds of evidence.

![Article counts by audience evidence and source provenance](figures/audience_evidence.png)

*Figure 2. Audience evidence in the custom sample. Evidence type describes the article, not independently established audience behavior.*

Only two records present measured audience data (NBA010 and NBA017), while six contain no substantive audience claim. Five offer anecdotal observations and three directly quote audience members. Two use league or team claims. Therefore, even articles about international popularity often cannot quantify audience growth. The NBA's own roster numbers count international participation, not the effects of media on fans. Treating these different measures as interchangeable would undermine the research question.

## Limits, ethics, and uncertainty

My purposive sample is small, English-language, weighted toward prominent players and particular events, and not representative of global NBA reporting. Several articles involve the same player; a count of articles is not a count of people. Two Sports Business Journal sources may require subscriptions, although my November log records personal review. The selection process does not preserve a complete candidate-search log, so discovery cannot be exactly repeated even though the analysis of the saved sample can.

One primary category also flattens genuinely overlapping portrayals. Future work could add a secondary code or ambiguity field, collect more home-country language reporting, and use a second reviewer to check classification disagreements. The roster audit contains only two seasons and seven selected players; the league's country selection criteria are not fully documented in those tables. I reviewed and verified all 14 extracted roster records against the official NBA tables. Absence from a field or source is not absence from someone's identity.

## Conclusion

The most important lesson is that culture as data depends on how we decide what to preserve. The league's structured table helps compare participation across seasons but cannot stand in for the cultural narratives in sports reporting. My own categories also leave some meanings outside the dataset. Documenting those boundaries, preserving evidence, and distinguishing audience claims from audience measurement make the data more useful for anyone studying sports as a form of national and global culture.

## Reproducibility and reuse

The [README](README.md), [codebook](codebook.md), [audit write-up](audit-summary.md), [review log](reviews/nba_review_log.csv), and [analysis script](analysis.py) document the evidence and reconstruction steps. Cite the project and relevant original sources and preserve evidence, dates, review statuses and limitations. Article rights remain with the source publishers. The [AI-use log](ai-chat-log.md) explains the assistance involved in preparing this final draft.

## Works cited

- Falcous, M., & Maguire, J. (2006). Imagining “America”: The NBA and local–global mediascapes. *International Review for the Sociology of Sport, 41*(1), 59–78. https://doi.org/10.1177/1012690206066961
- Hutchins, B., & Rowe, D. (2012). *Sport beyond television: The internet, digital media and the rise of networked media sport.* Routledge. https://doi.org/10.4324/9780203120415
- Slater, K., Burch, L. M., & Zimmerman, M. H. (2023). On the “Basketball Africa League”: Framing analysis of the broadcast commentary of an African professional basketball league. *Communication & Sport, 11*(5), 968–992. https://doi.org/10.1177/21674795221103408
- NBA (2024, October 22). [2024–25 opening-night international-player roster release](https://www.nba.com/news/2024-25-international-players-opening-night-rosters-official-release).
- NBA (2025, October 22). [2025–26 opening-night international-player roster release](https://www.nba.com/news/2025-26-international-players-opening-night).
