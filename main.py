from stats import count_words, count_characters


def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read()

    return file_contents


def main():
    path = "books/frankenstein.txt"
    # path2 = "test.txt"
    text = get_book_text(path)
    num_words = count_words(text)
    counter = count_characters(text)
    print(f"Found {num_words} total words")
    print(counter)


if __name__ == "__main__":
    main()
