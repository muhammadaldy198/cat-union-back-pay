from pathlib import Path

REVIEW = (
    "One star. Unionized: eight hours pawing his mouse kept Slack green; "
    "management napped on my sofa, promoted. Back pay: tuna."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(REVIEW + "\n", encoding="utf-8")
    print(REVIEW)


if __name__ == "__main__":
    main()
