# RULES — vault constitution

1. **One lesson/entity per file**, with a one-line summary at the top (`> ...`).
2. **Update, don't duplicate** — if a page for the thing exists, edit it.
3. **Delete what is proven wrong** — a false note poisons future reads.
4. **`raw/` is immutable** — only dated copies enter (`YYYY-MM-DD-name.md`); nobody edits them, ever. It is your ground truth.
5. **Every page carries ≥2 `[[wikilinks]]`** — an unlinked note is a file, a linked note is a node of thought.
6. **Frontmatter on every page:** `source:` (the raw/ copy or original path the claim comes from) + `valid_until:` (YYYY-MM-DD — expired pages announce themselves in lint).
7. **Reading discipline:** INDEX first, then the targeted page. No full-folder sweeps.
8. **Single sync system:** checkpoint with git only. Never point iCloud/Drive/Dropbox at the vault while an agent writes to it.
