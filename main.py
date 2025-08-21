import sys

if len(sys.argv) != 2:
    print("Usage: python main.py <path_to_book_text>")
    sys.exit(1)

filepath = sys.argv[1]

from stats import get_num_words, get_character_count, sort_on, sort_character_count

def get_book_text(filepath):
    with open(filepath) as f:
        return f.read()

def main():
    book_text = get_book_text("books/frankenstein.txt")
    num_words = get_num_words(book_text)
    print(f"Found {num_words} total words")
    character_count = sort_character_count(get_character_count(book_text))
    for char_dict in character_count:
        print(f"{char_dict['char']}: {char_dict['num']}")

main()