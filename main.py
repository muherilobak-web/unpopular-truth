# This program writes one short, brutally honest sentence about a small everyday habit to the output file.
import os


SENTENCE = "You flip your phone face down at dinner to advertise discipline you don't have, then spend the meal thinking about it."


def pick_output_dir():
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(env_dir)
    candidates.extend(["/output", "./output", "."])
    for candidate in candidates:
        try:
            os.makedirs(candidate, exist_ok=True)
        except OSError:
            continue
        if os.access(candidate, os.W_OK):
            return candidate
    return "."


def main():
    output_dir = pick_output_dir()
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SENTENCE + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
