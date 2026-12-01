# Entry program for a make.fun one-line contest.
# Venus approves; the reviewer never reads.
LINE = "Venus enters your code review this week: a stranger will approve your work without reading a word of it, and you will feel strangely loved and deeply unsafe."


def main():
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
