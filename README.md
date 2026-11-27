# Text Analysis Utility
#### Video Demo: https://youtu.be/lDXXTfyZjyA
#### Description:

Text Analysis Utility is a command-line Python program that takes plain text and calculates three basic readability metrics: total word count, total sentence count, and estimated reading time in minutes. I built it as a lightweight tool for quickly checking essays, notes, drafts, or articles directly from the terminal without opening a word processor or pasting text into a web page.

The program supports two ways of providing input. If you pass a file path as a command-line argument (for example, `python project.py sample.txt`), it opens the file with UTF-8 encoding and analyzes its contents. If the file does not exist, the program exits cleanly with a `File not found` message instead of showing a raw traceback. If you run `python project.py` with no arguments, it prompts you to type or paste text directly into standard input and finishes reading once you send EOF (`Ctrl+Z` followed by `Enter` on Windows, or `Ctrl+D` on macOS and Linux).

### Project Files

- `project.py`: Contains the main entry point and the three core analysis functions at the top level:
  - `main()`: Handles command-line arguments and standard input, calls the three analysis functions, and prints the formatted Text Analysis Report.
  - `count_words(text)`: Uses `re.findall(r"\b\w+(?:'\w+)?\b", text)` to match word tokens along word boundaries (keeping contractions and possessives like `CS50's` as one word) and returns the total number of matches.
  - `count_sentences(text)`: Splits the input on one or more sentence-ending punctuation marks (`[.!?]+`), strips surrounding whitespace, discards empty strings, and returns the count of non-empty sentences.
  - `estimate_reading_time(word_count, wpm=200)`: Calculates reading time by dividing `word_count` by `wpm` (defaulting to 200 words per minute) and rounding to one decimal place. If `word_count` is zero or negative, it returns `0`.
- `test_project.py`: Contains unit tests written for `pytest` covering `count_words`, `count_sentences`, and `estimate_reading_time`, including empty inputs, standard sentences, and different word counts.
- `requirements.txt`: Lists the external dependency needed to run the test suite (`pytest>=7.0.0`). The program itself relies only on Python's standard library (`re` and `sys`).
- `README.md`: Documents the purpose, usage, structure, and design decisions of the project.

### Usage

Install dependencies for testing:

```bash
pip install -r requirements.txt
```

Analyze a text file:

```bash
python project.py path/to/file.txt
```

Or analyze text from standard input:

```bash
python project.py
```

Run the test suite:

```bash
pytest
```

### Design Choices

I made a few deliberate trade-offs to keep the tool simple, predictable, and dependency-free at runtime:

- **Regular expressions over `str.split()`:** Splitting on whitespace alone treats attached punctuation inconsistently and can produce noisy counts when text contains multiple spaces, tabs, or line breaks. Using `\b\w+(?:'\w+)?\b` handles irregular whitespace and apostrophes cleanly using only Python's built-in `re` module.
- **Handling punctuation runs and unpunctuated text:** Splitting sentences with `[.!?]+` handles repeated punctuation like `...` or `?!` without creating blank entries, and filtering out empty segments ensures trailing punctuation does not inflate the count. At the same time, a line of text without terminal punctuation is still counted as one sentence rather than zero.
- **Configurable reading speed:** I chose 200 words per minute as the default because it sits in the middle of typical silent reading speeds for general prose, while keeping `wpm` as an optional parameter so callers or future extensions can adjust it without changing the function signature.
- **Standard library only for runtime:** Avoiding heavy NLP libraries keeps startup instant and makes the script portable across any standard Python 3 environment.
