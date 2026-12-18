import os

ENTRY = "Opening the fridge at midnight is really just checking if the groceries have unionized yet and voted on who has to become the snack."

assert 1 <= len(ENTRY) <= 280, len(ENTRY)
assert ENTRY.count(".") == 1 and "\n" not in ENTRY  # one sentence, one line
for _token in ("Opening the fridge at midnight", "groceries have unionized", "voted", "become the snack"):
    assert _token in ENTRY, _token


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
