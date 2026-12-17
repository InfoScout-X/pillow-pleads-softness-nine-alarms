"""The Pillow's Alibi: One Funny Line

Gate: /output/entry.txt, UTF-8, 1-160 characters.
Revised: courtroom plea in a pillow voice; blame lands on the ninth alarm.
"""

import os

ENTRY = "I plead softness: he set nine alarms, I absorbed eight, and the ninth one clearly wasn't even trying."


def main() -> None:
    assert 1 <= len(ENTRY) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Design notes — the pillow's alibi.
# The premise flips the usual morning blame: instead of the
# sleeper accusing the alarm, the pillow pleads its own case
# like a suspect with a lawyer. Softness is its whole defence
# — it never promised to wake anyone, it only promised to be
# comfortable, and it delivered. Nine alarms is the number
# that sells it, because everyone has snoozed through a small
# army of them and still blamed the bed. Keeping it to one
# line forces the courtroom voice and the confession into the
# same breath. The pillow stays sympathetic rather than smug,
# so the reader laughs at themselves, not at the pillow.
# It is the rare excuse that is also completely true.
#
# Revision notes.
# The alarm clock was considered as the defendant and rejected:
# alarms are annoying, so nobody would acquit one. The pillow
# wins the trial because its only crime is competence. An
# earlier draft used five alarms; nine tested funnier because
# it implies a whole strategy of staggered snoozes that still
# failed. The line also avoids naming a time, so it works for
# students, shift workers and new parents alike. If it ever
# gets a follow-up, the blanket should testify next — it has
# been an accomplice for years and shows no remorse at all.
# Until then, the pillow rests its case, literally.
