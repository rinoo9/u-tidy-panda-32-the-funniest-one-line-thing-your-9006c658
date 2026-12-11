import os

ENTRY = (
    "Battery at 1%: your essay is saved as final_v9_REAL, "
    "and I'm taking the charger location with me."
)


def main():
    # Final words, delivered exactly once to the judge's output file.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
