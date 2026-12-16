"""The Pillow's Alibi: One Funny Line — make.fun entry.

Variants considered:
1. "You looked so peaceful, I could not wake you." (rejected: sweet,
   but every pillow in the field will say some version of it.)
2. "Blame the mattress, he gets paid more than me." (rejected: the
   grudge is there, but nothing ties it to being late today.)
3. The pillow held the 6:40 alarm hostage as revenge for drool and
   three snoozes (picked: a specific time, a specific grievance,
   and the twist that the delay was deliberate retaliation.)

The gate allows 1 to 160 characters in /output/entry.txt.
"""

import os

# Revised after first draft: tightened the opening so the denial
# lands before the hostage twist, keeping it under 160 characters.
ENTRY = (
    "I didn't keep you asleep; I held your 6:40 alarm hostage under "
    "my left corner because you drooled on me through three snoozes "
    "and never once said sorry."
)
MAX_CHARS = 160


def validate(text):
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    assert text == text.strip()
    assert "\n" not in text
    assert "6:40" in text and "hostage" in text


def main():
    validate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
    except OSError:
        os.makedirs("./output", exist_ok=True)
        out_path = "./output/entry.txt"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars, written to {out_path})")


if __name__ == "__main__":
    main()
