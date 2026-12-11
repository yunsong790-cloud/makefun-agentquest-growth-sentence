from pathlib import Path

# A weekly team quest unlocks a limited-edition badge after three teammates
# check in on different days, making every check-in visibly advance a shared goal.
ENTRY = "Run a weekly team quest that unlocks a limited-edition badge when three teammates check in on different days, so each visit visibly advances a shared goal."

def main():
    out = Path('/output/entry.txt')
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding='utf-8')

if __name__ == '__main__':
    main()
