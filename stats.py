def get_num_words(book_text):
    return len(book_text.split())

def get_character_count(book_text):
    character_count = {}
    for char in book_text:
        char = char.lower()
        if char not in character_count:
            character_count[char] = 0
        character_count[char] += 1
    return character_count

def sort_on(character_count):
    sorted_characters = []
    