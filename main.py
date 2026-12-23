"""make.fun entry: The Funniest One-Line Excuse Your Elevator Gave for Stopping Between Floors."""

import os

ENTRY_TEXT = "I am holding between floors eight and nine until whoever replaced my cast-bronze lanterns with flat plastic stickers meditates on true aesthetics."


def main():
    output_dir = "/output"
    filename = "entry.txt"

    target_path = os.path.join(output_dir, filename)

    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(target_path, "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
        print(f"Successfully wrote entry to {target_path}")
    except (PermissionError, OSError):
        fallback_path = filename
        with open(fallback_path, "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
        print(f"Fallback: successfully wrote entry to {fallback_path}")


if __name__ == "__main__":
    main()
