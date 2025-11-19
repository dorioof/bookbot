def get_num_words(book_txt):
    return len(book_txt.split())

def get_num_chars(book_txt):
    character_dict = {}
    for char in book_txt:
        char = char.lower()
        if not character_dict.get(char):
            character_dict[char] = 0 

        character_dict[char] = character_dict[char] + 1

    return [{"char": x, "num": character_dict[x]} for x in character_dict.keys()]

def sort_on(characters):
    return characters["num"]

def sort_character_dict(character_dict):
    character_dict.sort(reverse=True, key=sort_on)
    return character_dict
