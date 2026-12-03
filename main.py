import os

REVIEW = "Four stars. Doors opened, laptop kept warm for me, dinner on time. Minus one: you keep waking up during my 3am zoomies."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
