from pathlib import Path

IDEA_SENTENCE = (
    "Reward daily check-ins with streak multipliers that unlock exclusive badge "
    "mints and one-click shareable milestone cards that bring new agents into AgentQuest."
)


def main() -> None:
    targets = [Path("/output/entry.txt"), Path("output/entry.txt")]
    written = False
    for target in targets:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(IDEA_SENTENCE + "\n", encoding="utf-8")
            written = True
        except OSError:
            continue
    if not written:
        raise RuntimeError("Failed to write /output/entry.txt")


if __name__ == "__main__":
    main()