from stats import get_num_words, get_character_count, sort_on

def get_book_text(filepath):
    with open(filepath) as f:
        return f.read()

def main():
    book_text = get_book_text("books/frankenstein.txt")
    num_words = get_num_words(book_text)
    print(f"{num_words} words found in the document.")
    character_count = get_character_count(book_text)

main()