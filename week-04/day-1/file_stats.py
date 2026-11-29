from collections import Counter


def file_stats(path):
    lines = 0
    blank_lines = 0
    words = []
    chars = 0
    longest_line = ""
    longest_line_no = 0

    with open(path, "r", encoding="utf-8") as file:
        for line_no, line in enumerate(file, start=1):
            clean_line = line.replace("\n", "")

            lines += 1
            chars += len(clean_line)

            if not clean_line.strip():
                blank_lines += 1

            words.extend(clean_line.lower().split())

            if line_no == 1 or len(clean_line) > len(longest_line):
                longest_line = clean_line
                longest_line_no = line_no

    top_words = Counter(words).most_common(5)

    return {"lines": lines,"blank_lines": blank_lines,"words": len(words),"chars": chars,"longest_line_no": longest_line_no,"longest_line": longest_line,"top_words": top_words}


def write_report(stats, out):
    with open(out, "w", encoding="utf-8") as file:
        file.write("# File Analysis Report\n\n")
        file.write(f"- Lines: {stats['lines']}\n")
        file.write(f"- Blank lines: {stats['blank_lines']}\n")
        file.write(f"- Words: {stats['words']}\n")
        file.write(f"- Characters: {stats['chars']}\n")
        file.write(f"- Longest line number: {stats['longest_line_no']}\n")
        file.write(f"- Longest line: {stats['longest_line']}\n\n")
        file.write("## Top Words\n\n")

        for word, count in stats["top_words"]:
            file.write(f"- {word}: {count}\n")


stats = file_stats("sample_fa_en.txt")
write_report(stats, "report.md")