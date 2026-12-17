"""Write the one-line bug-report entry to /output/entry.txt."""

from pathlib import Path

ENTRY = 'Security camera keeps alerting "unknown man in kitchen at 3 a.m." — it\'s always me eating shredded cheese from the bag'


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
