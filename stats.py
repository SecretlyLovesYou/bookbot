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

def sort_on(item):
    return item["num"]
    
def sort_character_count(character_count):
    char_dicts = []
    for char, count in character_count.items():
        char_dicts.append({"char": char, "num": count})
    char_dicts.sort(reverse=True, key=sort_on)
    return char_dicts