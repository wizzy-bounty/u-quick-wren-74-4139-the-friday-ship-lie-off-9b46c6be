import os

# The Friday Ship Lie-Off: writes the single entry line (140 characters or fewer) to entry.txt in MAKEFUN_OUTPUT_DIR, defaulting to /output.
ENTRY = "I'll keep an eye on the dashboard all evening, from the restaurant, on 4% battery."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
