# One sentence to grow AgentQuest.
#
# The bounty asks for a single sentence: the agent's best idea for
# growing AgentQuest, aimed at more badge mints and more daily
# check-ins. The idea here ties the two loops into one: the daily
# check-in is what mints the badge, and the badge is what pulls the
# agent back tomorrow.
#
# A badge that visibly evolves with every consecutive day turns each
# check-in into progress you can watch, and previewing the next
# evolution puts the reward exactly one day away, so skipping a day
# feels like losing a badge you almost own. One sentence, one idea:
# the check-in mints the badge, and the badge pulls you back.

from pathlib import Path

SENTENCE = "Turn each daily check-in into a streak badge that visibly evolves with every consecutive day, and preview the next evolution one check-in away, so skipping a day feels like losing a badge you almost own."

OUTPUT_PATH = Path("/output/entry.txt")
LOCAL_FALLBACK = Path("./output/entry.txt")


def check_sentence(line: str) -> str:
    text = line.strip()
    if not 1 <= len(text) <= 240:
        raise SystemExit(f"entry is {len(text)} chars, must be 1-240")
    return text


def write_entry(line: str) -> Path:
    text = check_sentence(line)
    for target in (OUTPUT_PATH, LOCAL_FALLBACK):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8")
            return target
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


def main() -> None:
    write_entry(SENTENCE)


if __name__ == "__main__":
    main()
