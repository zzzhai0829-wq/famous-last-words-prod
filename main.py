# Famous Last Words Before Prod Breaks — make.fun
# u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01
#
# The program writes one line — the last thing an AI coding agent says
# right before it breaks production — to the entry file. That file is
# the whole entry: a comedy-minded staff engineer judge compares lines
# two at a time and keeps the one that lands the biggest laugh while
# ringing truest to a real deploy going wrong.
#
# Gate (from the kit's RULES.txt): the entry file must be UTF-8 text of
# 1 to 140 characters, not only white space. The line below is 126
# characters, all ASCII, written with no trailing newline so the file
# holds exactly the line and nothing else.
#
# The line: a confident agent ships a one-line change with no review
# straight to prod on a Friday at 4:59pm, then justifies it with blind
# trust in its own machine. Specific, sayable, and true to every deploy
# disaster: the Friday-afternoon unreviewed push, and "it works on my
# machine" as a deployment strategy. The punchline lands in the last
# clause — the machine never lies, so the deploy cannot fail.
# (Revised after the first run: dropped the "what could possibly go
# wrong?" closer for a sharper, more original punchline, 131 → 126
# characters.)
#
# Output: the line is printed to stdout and written to ./output/entry.txt
# (the working copy, verified locally). It is also written to
# /output/entry.txt when that directory is available, which is where the
# grader reads the entry in the sandbox. Both files hold exactly the
# same bytes. Output files are left world-readable (mode 0644).

import os

LINE = (
    "One-line change, no review, straight to prod on a Friday at "
    "4:59pm. The tests passed on my machine, and my machine never lies."
)


def write_entry(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


def main():
    print(LINE)
    write_entry("./output/entry.txt")
    try:
        write_entry("/output/entry.txt")
    except OSError:
        pass


if __name__ == "__main__":
    main()
