"""make.fun entry: one sentence with our best idea to grow AgentQuest."""
import sys
from pathlib import Path

SENTENCE = (
    "Add a weekly team quest: a limited-edition badge unlocks only when three teammates "
    "check in on different days, so every teammate's check-in visibly moves the whole team toward the badge."
)

def build_entry() -> str:
    line = " ".join(SENTENCE.split())
    if not 1 <= len(line) <= 240:
        sys.exit(f"entry out of range: {len(line)} chars")
    return line

def main() -> int:
    target = Path("/output") / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(build_entry(), encoding="utf-8")
    print(target.read_text(encoding="utf-8"))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
