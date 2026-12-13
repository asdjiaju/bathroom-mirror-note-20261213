import os

# A sticky note left on the bathroom mirror for a partner to find in the
# morning: a dry joke about the snoring that turns into an affectionate
# nickname, a small act of care (coffee on), and the warmth underneath both.
# The first draft ended "Love you anyway", which read grudging; waking up
# smiling says the same thing with delight instead of tolerance.
LINE = "You snored like a tiny tractor all night and I still woke up smiling. Coffee's on. Love you, tractor."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Write exactly the line, with no trailing newline (the gate is 1-140 chars).
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
