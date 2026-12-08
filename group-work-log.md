# Group A3 work log

IS310 · Fall 2026

This log records dated project work and group meetings. The entries below draw on project files and GitHub history. Dates attached to documents or commits describe that work. Add meeting dates, attendance, discussion, and contributions from the group’s own notes as they are confirmed.

## Division of labor

- **Mason Le:** Soccer development and athlete mobility. Project planning, organization of the individual soccer dataset, passage-based coding revisions, and preparation of the roster audit and soccer presentation example.
- **Joy Sengupta:** Tennis players who change national representation. Designed the tennis strand, reviewed and approved its coding and directed the fixes. Claude Code did most of the building, which is logged in the strand's `ai-chat-log.md`.
- **Group follow-up:** Each member should add their project responsibilities, shared tasks, and contributions to this summary and the relevant dated entries.

## 2026-09-15

### What We Worked On

- Milestone 1 project planning for Group A3’s study of sports media and national and global culture.

### Decisions

- The planning document proposed a shared focus on sports and digital media. Mason’s strand focused on pathways through which soccer players seek or gain access to training and playing opportunities abroad.

### Contributions

- **Mason:** Added the initial group planning document to GitHub, including the soccer project question and a proposed collaboration plan. The soccer section identified recruitment networks as context for interpreting the media coverage. [Planning document](milestoneOne.md) · [Planning commit](https://github.com/CultureAsData-UIUC/is310-fall-2026-group-a3/commit/2a3deb86c172a217bbc18afa4523fd2abf96862c)

### Next Steps

- **Mason:** Identify soccer coverage and define which parts of a player’s pathway can be captured in the dataset.

## 2026-10-22

### What We Worked On

- The dated Milestone 2 group draft documented the pilot and collection plan. It assigned Mason the soccer strand, covering development, relocation, opportunity, and domestic pathways. [Milestone 2 group draft](Milestone%202/IS310_Milestone_2_Starter/milestone_2_group_draft.md)

### Decisions

- The draft proposed one published article or interview per record, along with a source link, a passage locator, and an evidence note. It described the starter coding as provisional.

### Contributions

- **Group follow-up:** Add who selected the pilot sources, wrote the draft, or ran the dataset checks. The draft documents proposed responsibilities.

### Next Steps

- **Mason:** Develop the individual soccer dataset and distinguish the different pathways described in the source material.

## 2026-10-28

### What We Worked On

- Built the tennis representation-change strand for Milestone 2: 10 players, 75 media items (48 in English, 25 in Russian, 1 in French and 1 in Italian), plus a preview audit of the Sackmann match data.

### Decisions

- One row is one media item. Rublev and Sabalenka stay in as neutral-status cases, next to the players who changed federations.
- Added the `national_claiming` and `multiple_identity` frames after a full read of the items. Cut 2 duplicate items.

### Contributions

- **Joy:** Designed the tennis strand and opened [Pull request #3](https://github.com/CultureAsData-UIUC/is310-fall-2026-group-a3/pull/3). Claude Code wrote most of the scripts, the first-pass coding and the draft docs. All of that is logged in `Milestone 2/joy_tennis_nationality/ai-chat-log.md`.

### Next Steps

- **Joy:** Review all 75 classifications and check the references.

## 2026-11-01

### What We Worked On

- Integrated the individual tennis project into the shared repository.

### Decisions

- Pull request #3 added the tennis nationality-switching work to the group repository as a dedicated project folder.

### Contributions

- **Joy:** Reviewed and approved the 75 tennis classifications and recorded it in `reviewed_by`. Claude Code checked the 3 references against publisher records, fixed a wrong summary of Jansen and revised the reflection's Use of AI section at my direction.
- **Mason:** Merged Joy’s Milestone 2 pull request. [Pull request #3](https://github.com/CultureAsData-UIUC/is310-fall-2026-group-a3/pull/3) · [Merge commit](https://github.com/CultureAsData-UIUC/is310-fall-2026-group-a3/commit/333f2fbd72d3300b176e1bd049288eac97d5aff0)

### Next Steps

- **Mason:** Continue organizing the individual soccer work.
- **Joy:** Wait for instructor feedback on the tennis strand.

## 2026-11-18

### What We Worked On

- Revised the soccer mobility strand following Milestone 2 feedback.

### Decisions

- Gave academy development, professional transfers, family relocation, passport access, and national-team choices separate codes. Used the Brenden Aaronson transfer to test how media accounts could be compared with an institutional transaction record.

### Contributions

- **Mason:** Created an individual folder for the 25 soccer articles and interviews, revised the passage locators and evidence notes, and documented the distinction between the date of a transfer announcement and the reported transfer date. Wrote a reflection on how the reporting about Aaronson’s arrival adds context to the transfer record. [Initial revision](https://github.com/CultureAsData-UIUC/is310-fall-2026-group-a3/commit/edf7b85af16f5225f110c53c8bff3b3d97512a80) · [Passage coding revision](https://github.com/CultureAsData-UIUC/is310-fall-2026-group-a3/commit/95fe0be4214d2f2e6b72fd2ec7cb85527c09c6d3) · [Reflection](https://github.com/CultureAsData-UIUC/is310-fall-2026-group-a3/commit/f4140dbf0fd59096cd7bc2c534466b5cbdeb7afa)

### Next Steps

- **Mason:** Expand the audit and complete personal review of the media classifications, starting with the three accounts that rely on indexed excerpts.

## 2026-12-05

### What We Worked On

- Prepared the soccer contribution to the final presentation and the individual submission.

### Decisions

- Expanded the Aaronson transfer pilot into a comparison of U.S. Soccer’s 2026 World Cup roster cards and their linked bios. Ten of the twelve individually named media subjects appeared in the guide. The ten bios named youth training, while the short cards omitted it.
- Used the Aaronson example to propose a group principle for discussion. Keep birthplace, hometown, club, and national-team association in separate fields and preserve source evidence.

### Contributions

- **Mason’s soccer strand:** The roster audit, reproducible notebook, essay draft, and presentation materials were prepared with AI assistance. The audit evidence and methods are documented on Mason’s branch. The 25 media codes remain provisional pending Mason’s personal review. [Project folder](https://github.com/CultureAsData-UIUC/is310-fall-2026-group-a3/tree/masonleNov18revisions/Milestone%202/mason_soccer_mobility) · [Milestones 3–4 commit](https://github.com/CultureAsData-UIUC/is310-fall-2026-group-a3/commit/e366f5fd4f2a0fe4710155db9c8e6e888d25f7d1)

### Next Steps

- **Mason:** Rehearse the Aaronson example and GitHub walkthrough, review the evidence and essay, and coordinate adding the soccer folder to the final group submission.
- **Group:** Confirm the principles and demo roles, add dated contributions from the remaining members, and verify this log together.

## 2026-12-07

### What We Worked On

- Responded to the Milestone 2 instructor feedback on the tennis strand (PR #4).

### Decisions

- Fixed 44 rows in the tennis CSVs, where an unquoted comma pushed note text into `reviewed_by`. Added validator checks for rows with extra fields and for unknown reviewer names, then reran the reports.

### Contributions

- **Joy:** Asked for the fix and approved it. Claude Code made the changes. [Pull request #7](https://github.com/CultureAsData-UIUC/is310-fall-2026-group-a3/pull/7)

### Next Steps

- **Joy:** Present the tennis example on Dec 8. For the final project, separate citizenship, federation and neutral status, document where each country code comes from, and rewrite the essay in my own words.

## Template for additional sessions

### YYYY-MM-DD

#### What We Worked On

- Add the focus of the meeting or work session.

#### Decisions

- Record the choices the group made and any questions still open.

#### Contributions

- Add each contributor’s first name and the specific work they did. Link to evidence when available.

#### Next Steps

- Add each task and its owner.
