import os

def main() -> None:
    """Generate the growth pitch sentence for AgentQuest and write it to /output/entry.txt."""
    output_dir: str = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
    except Exception:
        output_dir = "./output"
        os.makedirs(output_dir, exist_ok=True)

    entry_path: str = os.path.join(output_dir, "entry.txt")

    # One sentence that proposes a single way to grow AgentQuest toward more badge mints and more daily check-ins:
    # - Clear, concrete, executable soon
    # - Cause-and-effect that holds up
    # - Works with profiles, badges, and check-ins
    # - Single reading, no jargon/hype
    sentence: str = "Introduce a daily streak milestone bonus that mints exclusive rare badges when users complete check-ins for seven consecutive days."

    length: int = len(sentence)
    if not (1 <= length <= 240):
        raise ValueError(f"Sentence length {length} is out of bounds (1-240 characters required).")

    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(sentence)

    print(f"Successfully wrote {length} characters to {entry_path}")

if __name__ == "__main__":
    main()
