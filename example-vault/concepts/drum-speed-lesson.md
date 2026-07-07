---
source: raw/2026-01-15-meeting-notes.md
valid_until: 2026-12-31
---

One-line summary: match drum speed to the roast profile — a fast (espresso) drum-speed setting scorches a slow light-roast batch.

# Drum-speed lesson

On the [[roastmaster-3000]], drum speed must match the roast profile being run, not be left over from the previous batch. A light-roast filter batch run at the fast (~48 rpm) espresso-roast speed spends too long against the drum wall relative to its intended internal-temp ramp, and scorches on one side before the core catches up.

## The rule going forward

Before starting any batch at [[acme-coffee-roasters]], confirm the drum-speed setting matches the roast profile for that batch — don't assume the previous setting is correct. Record the setting used in the batch's entry per [[batch-logging]], so a future scorch (if it happens) can be diagnosed against a real record instead of guesswork.
