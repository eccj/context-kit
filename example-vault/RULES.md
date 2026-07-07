One-line summary: the constitution — the rules every page in this vault must follow.

# RULES — Vault Constitution

This is a demo/example vault. Every fact in it is invented for illustration; "Acme Coffee Roasters" and everything under it do not exist.

## The rules

1. **One lesson or one entity per file.** Each page in `entities/` or `concepts/` covers exactly one thing. Don't merge two lessons into one file — split them.
2. **Top-of-page summary.** The first line of every page (after frontmatter) is a single-sentence summary of what the page contains. A reader should be able to skim just the first lines of every page and understand the whole vault.
3. **Update, don't duplicate.** When new information supersedes an existing page, edit that page in place. Do not create `page-v2.md` or a second page covering the same entity/lesson.
4. **Delete what's wrong.** When a page turns out to be incorrect, remove the wrong content — don't leave it "for history." History lives in `raw/`, not in the distilled layer.
5. **`raw/` is immutable.** Files under `raw/` are dated captures (meeting notes, logs, source dumps) and are never edited after being committed. If something needs correcting, a new dated file goes in — the old one stays as-is.
6. **≥2 wikilinks per page.** Every page in `entities/` and `concepts/` must contain at least two `[[wikilink]]`-style links to other pages. A page with fewer than two outgoing links is a sign it hasn't been integrated into the vault yet.
7. **Frontmatter is mandatory.** Every page in `entities/` and `concepts/` opens with YAML frontmatter containing:
   - `source:` — where the fact came from (a path under `raw/`, or an external reference)
   - `valid_until:` — a `YYYY-MM-DD` date after which the page should be re-checked

See [[INDEX]] for the front door into this vault, and [[acme-coffee-roasters]] for an example entity page that follows all of the above.
