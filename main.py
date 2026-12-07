from pathlib import Path

SETUP = "AI agents are interns with infinite confidence, no memory and a credit card"
PUNCHLINE = "they will happily rebuild your database at 3am and call it initiative."
ENTRY = ": ".join((SETUP, PUNCHLINE))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
