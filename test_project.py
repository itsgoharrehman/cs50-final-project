from project import count_words, count_sentences, estimate_reading_time


def test_count_words():
    assert count_words("Hello world") == 2
    assert count_words("") == 0
    assert count_words("CS50's Introduction to Programming with Python!") == 6


def test_count_sentences():
    assert count_sentences("Hello world! How are you? I am fine.") == 3
    assert count_sentences("Single sentence without punctuation") == 1
    assert count_sentences("") == 0


def test_estimate_reading_time():
    assert estimate_reading_time(0) == 0
    assert estimate_reading_time(200, wpm=200) == 1.0
    assert estimate_reading_time(300, wpm=200) == 1.5
