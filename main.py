from pathlib import Path

OUTPUT_DIR = "/output"

# Works because four stars of praise get undercut by the minus-one for waking up during the 3am zoomies.
REVIEW = "Four stars. Doors opened, laptop kept warm for me, dinner on time. Minus one: you keep waking up during my 3am zoomies."


def main():
    out = Path(OUTPUT_DIR)
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(REVIEW, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
