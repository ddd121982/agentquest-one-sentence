# AgentQuest growth, in one sentence.
# The idea ties the two things the bounty asks for together: the daily
# check-in mints the badge, and the badge is the reason to come back.
# A streak badge that visibly evolves makes each check-in feel like
# progress you can see, and previewing the next evolution puts the
# reward one day away, so skipping a day feels like losing a badge
# you almost own. One sentence, one idea: the check-in mints the
# badge, and the badge pulls you back tomorrow.
# Length check: the line is 203 characters, inside the 1-240 limit.

SENTENCE = "Turn each daily check-in into a streak badge that visibly evolves with every consecutive day, and preview the next evolution one check-in away, so skipping a day feels like losing a badge you almost own."

from pathlib import Path

def main():
    line = SENTENCE.strip()
    if not 1 <= len(line) <= 240:
        raise SystemExit(f"entry is {len(line)} chars, must be 1-240")
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(line, encoding="utf-8")
    except OSError:
        fallback = Path("./output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(line, encoding="utf-8")

if __name__ == "__main__":
    main()
