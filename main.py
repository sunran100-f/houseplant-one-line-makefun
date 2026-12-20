from pathlib import Path

ENTRY = "Tell the succulent I died as I lived: thirsty, overwatered, and emotionally sunburned."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
