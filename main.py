"""Cold email formula any sales team can send. Writes /output/entry.txt."""

import os

ENTRY = """Pick one subject:
1. quick idea for [company]'s [team/process]
2. [first name], saw [specific thing you noticed]
3. [pain] at [company]?

Hi [first name],

Saw [specific thing, e.g. you're hiring 3 support reps this month]. Most [role]s I speak to say [pain] eats about [hours or $] a week, usually landing on whoever's busiest already.

[Product] handles that part: [plain result, e.g. it drafts replies from your own help docs and your team just approves them]. [Similar company] went from [before] to [after] in [timeframe]. Happy to show the actual numbers, no deck.

Worth a 15-minute look Thursday or Friday morning? If it's not relevant, just say so and I'll close the loop.

[your name]
[title], [company]

Follow-up, send 3 working days later, same thread:
Subject: re: [original subject]

Hi [first name], floating this back up. If [pain] isn't a priority right now, a quick "not now" helps me too. Or want the 2-minute demo instead of a call?"""


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
