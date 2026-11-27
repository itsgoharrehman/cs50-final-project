import re
import sys


def main():
    if len(sys.argv) == 2:
        try:
            with open(sys.argv[1], "r", encoding="utf-8") as f:
                text = f.read()
        except FileNotFoundError:
            sys.exit("File not found")
    else:
        print("Enter text to analyze (Ctrl+Z or Ctrl+D on empty line to finish):")
        text = sys.stdin.read()

    words = count_words(text)
    sentences = count_sentences(text)
    minutes = estimate_reading_time(words)

    print("\n--- Text Analysis Report ---")
    print(f"Total Words: {words}")
    print(f"Total Sentences: {sentences}")
    print(f"Estimated Reading Time: {minutes} min")


def count_words(text):
    words = re.findall(r"\b\w+(?:'\w+)?\b", text)
    return len(words)


def count_sentences(text):
    sentences = re.split(r"[.!?]+", text)
    valid_sentences = [s.strip() for s in sentences if s.strip()]
    return len(valid_sentences)


def estimate_reading_time(word_count, wpm=200):
    if word_count <= 0:
        return 0
    return round(word_count / wpm, 1)


if __name__ == "__main__":
    main()
