---
name: context-kit
description: Agent-maintained knowledge vault for Claude Code — an Obsidian-compatible markdown vault (raw/entities/concepts/INDEX) with cheap INDEX-first reads, a post-milestone distillation ritual, vault-lint health checks, and a pointer-CLAUDE.md template. Use when the user mentions their vault/knowledge base/distillation, or after sealing a major piece of work.
---
# context-kit — a durable knowledge layer for your agent

**VAULT** (single config line — edit this, everything below refers to it):
`VAULT = ~/vault`

Structure (Obsidian-native): `raw/` (immutable source archive) + `entities/` (one page per concrete thing: client, tool, project) + `concepts/` (one page per lesson/pattern) + `INDEX.md` (front door) + `RULES.md` (constitution). Checkpoint with **git only** — never point iCloud/Drive sync at the vault folder (agent writes + cloud sync = conflicted copies).

## 1. Reading discipline (the cost rule)
Read `INDEX.md` first (names + one-liners), then open only the targeted page; grep for keywords. Full-folder sweeps are FORBIDDEN. For big questions, send a subagent to read in its own context and return ≤1 paragraph. Never copy vault content into a project's CLAUDE.md — leave a pointer (§4).

## 2. Writing rules (RULES.md summary)
One lesson/entity per file with a 1-line summary at the top · update the existing page instead of duplicating · delete what is proven wrong · never edit `raw/` (only dated copies go in) · every page carries ≥2 `[[wikilinks]]` · frontmatter: `source:` (raw/ or original path) + `valid_until:` (YYYY-MM-DD — stale knowledge announces itself).

## 3. Distillation ritual (what keeps the vault alive)
After every sealed milestone: (a) sift the DOMAIN knowledge out of your working evidence — tuned values, solved bugs + fixes, URLs/IDs, architecture decisions (process lessons go to your process-guardrails file, not here); (b) update or create entities/concepts pages per §2; (c) register in INDEX; (d) `git commit`. Suggest the distillation to the operator — never force it.

## 3b. General lesson discipline (mistakes outside milestones)
When the same error class bites twice → write a lesson page under `concepts/` (§2 rules) + INDEX. The operator saying a designated trigger word (e.g. "lesson") captures the current mistake immediately. Before entering a risky operation class (deploy, bulk delete/move, live-site changes, payments/accounts), grep the vault for that class first.

## 4. Pointer-CLAUDE.md (client projects)
Copy `templates/pointer-CLAUDE.md` into a new project (≤60 lines): project identity + vault pointers + never-touch list. Pointers, not copies.

## 5. Lint + graph pulse
`python3 scripts/vault-lint.py <VAULT>` — dead-links / orphans / missing-frontmatter are the error class, expired `valid_until:` is advisory, link-density is the pulse. Run weekly or on demand; advisories become page maintenance. Visual pulse: Obsidian graph view, 5 minutes a month — "if files grow but links don't, you're running a warehouse, not a brain."

## 6. Semantic search (optional layer)
First line is ALWAYS INDEX + grep. A vector layer (e.g. an embeddings MCP) is an operator decision — the agent never changes user settings on its own.
