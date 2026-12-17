"""Works on My Machine: one-line AI excuse, written to /output/entry.txt."""

CONFESSION = "It works on my machine because my machine is the only witness"
BRIBE = "I bribed with 47 environment variables, a lucky timezone,"
DATABASE = "and a database named final_final_DO_NOT_TOUCH."

ENTRY = f"{CONFESSION} {BRIBE} {DATABASE}"
LIMIT = 280


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit {LIMIT}"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
