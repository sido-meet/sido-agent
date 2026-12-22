# Personal knowledge-base standards

Use this as a default, not a rigid universal taxonomy. Base final categories on the actual contents, retrieval tasks, and existing conventions of the user.

## Folder routing

| Folder | Definition | Typical examples |
| --- | --- | --- |
| 00-Inbox | Unprocessed capture; review routinely | Web clips, rough ideas, uncategorized notes |
| 10-Projects | Active work with a specific outcome | SQL repair paper, subsidy experiment, graduate recruiting |
| 20-Areas | Ongoing roles without a fixed end | Research practice, career development |
| 30-Knowledge | Reusable explanations and mental models | GRPO, causal inference, SQL schema linking |
| 40-Sources | Source-bound reading notes and imported material | Papers, lectures, articles |
| 50-Journal | Chronological activities, meetings, retrospectives | Daily log, experiment diary |
| 90-Archive | Completed/inactive work kept for retrieval | Finished projects and old plans |
| 99-System | Templates, indexes, non-knowledge assets | Templates, overview page, attachments |

Do not create empty categories for aesthetics. Keep folder depth ideally within three to four levels. For a small vault, combine Areas and Journal with adjacent categories if it avoids trivial folders.

### Routing conflicts

- Project research note vs evergreen concept: put the specific experiment under Projects; extract transferable principles into Knowledge and link between them.
- Paper reading vs concept: keep source-specific findings under Sources; put independent synthesis under Knowledge.
- Project completed: move project to Archive only if the user wants inactivity reflected in the physical folders; alternatively mark it archived in metadata.
- A note relevant to two topics: choose one canonical location and cross-link. Never duplicate it solely to satisfy two folder trees.
- External code, large datasets, confidential workplace files: retain in their existing repositories or storage; link from an appropriate knowledge note rather than copying everything into Obsidian.

## Naming

| Note kind | Pattern | Example |
| --- | --- | --- |
| concept | Topic - precise question or concept | GRPO - 优势计算.md |
| paper | Year - short paper identifier - contribution | 2024 - PaperName - SQL修正.md |
| project artifact | Project - artifact | 智能补贴 - 因果建模方案.md |
| meeting or log | YYYY-MM-DD - event | 2026-11-17 - 实验复盘.md |
| knowledge map | reuse the vault's single overview page (`Home.md`); only create `MOC - topic.md` when the vault has no overview page | Home.md |

Be consistent with separators, date format, and terminology; support Chinese titles with standard English model or algorithm names. Avoid filename-invalid characters on Windows (including /, \, :, *, ?, ", <, >, |). Avoid redundant "最新版", "最终版", "新建", or numeric suffixes with no semantics. If two notes would collide, preserve both and mark for review.

## Metadata

Prefer a small, consistent YAML schema:

    ---
    type: concept
    status: seed
    created: 2026-11-17
    tags:
      - 需要复习
    aliases: []
    ---

Use the same names and meanings across notes. Suggested types: concept, paper, project, log, index. Suggested statuses: seed, active, stable, archived. A separate task manager may own task status; avoid maintaining identical data in multiple places.

- Date is the note creation date, not necessarily the source paper's publication date.
- Add source URL, DOI, or citation where used; never manufacture a source.
- Do not require manually maintained updated timestamps when filesystem modified time already serves the purpose. Automate it only if requested.
- Keep tags for a small set of cross-topic workflows such as 面试高频 / 待验证 / 需要复习. Use Properties for structured lifecycle metadata; use internal links for concepts.
- Use aliases for meaningful alternative names (e.g. technical English and Chinese terms), not as a substitute for descriptive titles.

## Content standards

Every mature concept note should answer: what is it, why does it exist, how does it work, where does it fail, what is it related to, what are the sources?

Every paper note should separate: research problem, claimed novelty, method, evidence, limitations, and the user's interpretation. Do not conflate a paper's assertion with independently verified truth.

Every project note should separate: goal and metric, constraints, alternatives considered, decision rationale, experimental evidence, outcome, next steps, and retrospective.

Logs should contain observations and events; link to updated concepts or decisions instead of duplicating the entire explanation each time.

Add a brief summary near the top where it helps retrieval. Avoid forcing unnecessary sections on tiny notes.

## Navigation and overview pages

Prefer one overview page per vault. If the vault already has a single home or overview page (for example `Home.md`), add new entries to the matching section of that page instead of creating a separate index note per topic. Split it into per-topic index notes (MOCs) only when the vault has no overview page and a domain genuinely needs its own curated entry point. An overview page is a navigation page, not another copy of the content.

When consolidating existing topic indexes, merge their entries into the overview page, archive the old index notes instead of deleting them, and rewrite inbound links to point at the overview page's sections.

## Audit and migration sequence

1. Inventory files and top-level folders. Preserve evidence of current paths, names, and links.
2. Sample representative note contents to infer actual categories. A filename alone often does not establish subject or function.
3. Identify exact duplicates by checksum; separately flag likely semantic duplicates for human review.
4. Propose the smallest useful taxonomy and naming rules with concrete examples.
5. Produce a dry-run table with current path, suggested path, evidence, confidence, collision risk, and link impact.
6. Pause for explicit approval before any bulk content migration. Verify an up-to-date backup.
7. For an approved change, batch a few reversible operations, handle internal links with Obsidian when possible, check file counts/checksums, and log changes.
8. Confirm that the user can navigate and retrieve representative notes; then scale the batch.

Do not assume all links can be corrected by string replacement: a Wikilink may include headings, blocks, aliases, embeds, or duplicate basenames, and an external application may rely on a path. Do not delete original material during exploratory consolidation.
