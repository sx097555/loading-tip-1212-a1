import os

TIP = "Tip: Ignore laundry long enough and clean clothes despawn into the chair, which is now legally a wardrobe."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TIP + "\n")


if __name__ == "__main__":
    main()
