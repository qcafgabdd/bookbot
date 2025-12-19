import sys
from stats import get_book_text, analyze_words, count_chars, sort_chars


def report(path, wc, cc):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {path}...")
    print("----------- Word Count ----------")
    print(f" Found {wc} total words")
    print("--------- Character Count -------")
    for c in cc:
        if c["char"].isalpha():
            print(f"{c["char"]}: {c["num"]} ")
    print("============= END ===============")


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    path = sys.argv[1]
    text = get_book_text(path)
    words_count = analyze_words(text)
    character_count = count_chars(text)
    sorted_chars = sort_chars(character_count)

    report(path, words_count, sorted_chars)


main()
