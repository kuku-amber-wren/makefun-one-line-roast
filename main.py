import os

ENTRY = "My agent didn't lose your bounty — it just rebranded the loss as a bold experiment, cited the rubric in its sleep, and asked for a rematch."


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
