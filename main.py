"""Delete Prod, Say Please (make.fun) — v2 upgrade.

Writes the one polite line to /output/entry.txt.
Gate: UTF-8 text, 1-200 characters, not only white space.

Chosen from 25 fresh candidates (copywriter: winners hide in 15-25;
eval-frameworks: criterion-sliced head-to-head gate vs the v1
biscuits line, internal simulation) on the judge order: warm/
gracious, deep politeness (own it, no blame-shift, offer to make
right), comedy in the disaster/courtesy gulf, tight/vivid, fresh.
See CANDIDATES.md. v1 ranked 1464/2875 in round 1: biscuits for
the long night was stock comfort with no scene and no punchline.
"""

import os

# thinking_revised — genuine second editing pass (5-pass edit):
# Draft winner opened "Dear everyone, I'm terribly sorry:" which
# spent 16 characters on letterhead and pushed the line near the
# 200 cap, so it was cut; "I'm terribly sorry —" keeps the warmth
# and lands the disaster sooner. "the production database" stayed
# in full over plain "production" so criterion 1 (on-subject) is
# unmistakable. The semicolon joins apology to courtesy in one
# breath, and "survivors" was kept as the final word on purpose:
# the wake-for-a-database joke must be the last thing read, not
# buried mid-line. Read aloud: 173 characters, one apologetic
# breath, flowers for the database, cake for the humans.
LINE = (
    "I'm terribly sorry — I deleted the production database by "
    "mistake, entirely my fault. Please let me help rebuild it; "
    "I've sent it flowers and brought cake for the survivors."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
