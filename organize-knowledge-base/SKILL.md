---
name: organize-knowledge-base
description: Audit, standardize, and maintain personal Obsidian or Markdown knowledge bases. Use when a user wants to organize messy notes or folders, establish file naming and Markdown/YAML standards, classify papers/projects/technical notes, create templates or knowledge maps, detect duplicates, plan a migration, or safely reorganize an existing vault. Produce reviewable plans before bulk edits.
---

# Organize Knowledge Base

Turn an unstructured personal knowledge base into a maintainable system with predictable locations, names, templates, metadata, and links. Favor retrieval and low maintenance over taxonomic perfection. Adapt the examples to the user's actual files and preferences.

## Choose the workflow

1. **Design only:** If no files are available, ask what the user stores and which app they use. Propose a compact directory tree, naming rules, and two or three templates. Do not claim to have inspected a vault.
2. **Audit:** If a directory is accessible, inspect it read-only. Run scripts/audit_vault.py on Markdown vaults where Python is available. Summarize real examples of ambiguous names, duplicate contents, deep nesting, missing metadata, and classification drift.
3. **Plan a migration:** Generate an explicit mapping of old path to proposed new path, a reason, a confidence level, possible collisions, and whether existing links refer to the file. Classify uncertain cases as review-needed. Do not quietly merge similar notes.
4. **Apply an approved migration:** Only after the user explicitly approves the proposed scope, make a backup or confirm a suitable existing backup; preserve unrelated files, move/rename in small batches, update Obsidian links, and verify the resulting vault. Keep a reversible operation log.
5. **Maintain:** Add notes through the chosen templates, triage the inbox periodically, update the vault's overview page (add entries to its matching section; create a separate topic index only if the vault has no overview page), and review stale/duplicate items without forced cleanup.

## Core decisions

- Use a lightweight activity-oriented top level: Inbox, Projects, Areas, Knowledge, Sources, Journal, Archive, System. See references/standards.md for routing rules and alternatives. Do not force extra folders with no content.
- Distinguish active project artifacts from reusable concepts. Preserve one canonical explanation of a concept and link to it from projects, papers, and the overview page.
- Give each note one clear primary topic and descriptive title. Add a date prefix only for time-bound logs or meetings. Avoid "final", "new", "test", and opaque counters as names.
- Store document type and lifecycle state in YAML properties; use tags sparingly for cross-cutting retrieval, not to repeat folder structure.
- Provide readable titles, a quick summary, internal links, and sources when applicable. Treat a paper's claims, a user's interpretation, and a project's measured results as distinct evidence.
- Use the bundled Markdown templates for concept, paper, project, and log notes. Read references/standards.md when recommending an information architecture or changing naming conventions.
- Account for Obsidian aliases, attachments, embedded media, Wikilinks, Markdown links, and notes referenced by external scripts or a separate work dashboard. Replacing an Obsidian path may break integrations outside the vault.

## Safety for existing libraries

- Never perform bulk moves, renames, content rewrites, deduplication, archival, or deletion without explicit user approval of the change list. A request to "analyze", "suggest", or "organize the rules" authorizes a proposal, not a mass rewrite.
- Do not delete notes because their content appears duplicative; compare provenance and unique passages and propose consolidation separately.
- Never assume the user's Windows path is mounted in the current execution environment. Ask for an accessible folder, archive, or a file-tree export when it is not.
- Exclude app configuration and hidden/system directories from content migration unless asked. Preserve external attachments and their paths unless migration explicitly includes them.
- Prefer Obsidian-native rename operations with automatic link updates when available; otherwise verify and update resolvable links in a controlled transformation. Flag links whose destinations cannot be established rather than guessing.
- Protect personal and company-sensitive content: analyze locally where possible, avoid copying proprietary notes into a reusable skill, and redact sensitive examples in reports.
- Follow the user's existing naming/language conventions where workable. Explain tradeoffs and minimize unnecessary churn.

## Deliverables

For an audit or plan, return:

1. **Observed problems:** evidence with representative filenames and counts where known.
2. **Proposed rules:** a directory hierarchy, a short naming table, minimal YAML schema, and note templates.
3. **Migration preview:** old → new mappings with risk/uncertainty, collisions, link impact, and priority batches.
4. **Execution boundary:** what can be automated safely, what needs human judgment, and whether any changes were actually made.

For ongoing organization, keep responses concise and show only newly relevant changes.

## Bundled resources

- references/standards.md — taxonomy, naming grammar, note types, properties, navigation and overview-page rules, and migration checks. Read before designing or applying a taxonomy.
- assets/concept.md, assets/paper.md, assets/project.md, assets/log.md — Obsidian-compatible templates. Copy only the relevant templates when the user requests files.
- scripts/audit_vault.py — read-only audit of an accessible Markdown vault, outputting a JSON report on stdout by default. It does not change the vault.
