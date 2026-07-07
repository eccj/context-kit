# context-kit

**A durable, agent-maintained knowledge vault for Claude Code.** Plain-markdown, Obsidian-compatible, zero dependencies (python3 stdlib only).

Your agent is brilliant and amnesiac: every session starts from zero. context-kit gives it a memory it can maintain itself — a folder of markdown pages with strict writing rules, a cheap reading discipline, and a linter that keeps the graph from rotting.

Inspired by Karpathy's *LLM knowledge base* pattern (raw → compiled wiki), Anthropic's context-engineering guidance (just-in-time retrieval, pointers over copies), and the practitioner vault ecosystem. Built and battle-tested alongside [goal-forge](https://github.com/eccj/goal-forge), an evidence-based contract compiler — the two compose (goal-forge produces sealed evidence, context-kit distills it into knowledge) but each works standalone.

## What's inside

```
SKILL.md                    the Claude Code skill (reading/writing/distillation discipline)
scripts/vault-lint.py       vault health: dead-links, orphans, missing frontmatter, expiry, link-density
templates/RULES.md          the vault constitution (copy into your vault)
templates/pointer-CLAUDE.md project pointer file (≤60 lines; points at the vault, never copies it)
example-vault/              a tiny fake vault (fictional coffee-roasting company) to try everything on
```

## Vault anatomy

- `raw/` — **immutable** source archive; only dated copies enter, nobody edits them.
- `entities/` — one page per concrete thing (a client, a tool, a machine).
- `concepts/` — one page per lesson or pattern.
- `INDEX.md` — the front door: every page, one line each. Agents read this first, then open only what the trail points at.
- Every page: 1-line summary on top, ≥2 `[[wikilinks]]`, frontmatter `source:` + `valid_until:`.

## Quickstart

```bash
git clone https://github.com/eccj/context-kit
cd context-kit

# lint the example vault (should exit 0)
python3 scripts/vault-lint.py example-vault

# install the skill (Claude Code)
mkdir -p ~/.claude/skills/context-kit
cp -R SKILL.md scripts templates ~/.claude/skills/context-kit/

# create your own vault
mkdir -p ~/vault/{raw,entities,concepts}
cp templates/RULES.md ~/vault/RULES.md
printf '# INDEX — front door\n' > ~/vault/INDEX.md
# then edit the single VAULT config line at the top of SKILL.md
```

Open the vault folder in [Obsidian](https://obsidian.md) ("Open folder as vault") to see the knowledge graph grow. Optional — the vault is just a folder; agents don't need the app.

Two rules that save vaults: **git is the only sync** (never point iCloud/Drive at it while an agent writes), and **run the linter weekly** — unmaintained wikis rot.

## Hızlı başlangıç (TR)

```bash
git clone https://github.com/eccj/context-kit && cd context-kit
python3 scripts/vault-lint.py example-vault        # örnek kasayı dene (EXIT=0)
mkdir -p ~/.claude/skills/context-kit && cp -R SKILL.md scripts templates ~/.claude/skills/context-kit/
```
Kendi kasanı kur (`raw/ entities/ concepts/ INDEX.md RULES.md`), `SKILL.md` tepesindeki `VAULT =` satırını kendi yoluna çevir, klasörü Obsidian'da "kasa olarak aç". Kural: senkron YALNIZ git; linter'ı haftalık koştur.

## License

MIT
