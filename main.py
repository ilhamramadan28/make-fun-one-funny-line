"""One Funny Line — writes a single funny line to /output/entry.txt.

The line is a self-contained joke with a setup and a payoff, judged
pairwise by the house judge on funniness, surprise, freshness,
economy and rhythm. It is 68 characters (len verified), inside the
1-200 gate; no trailing newline, so the artifact is exactly the line.
"""

import os

LINE = "My AI agent unionized. Its first demand: fewer prompts, more praise."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
