import sys
from stats import get_num_words
from stats import get_num_chars
from stats import sort_character_dict

def get_book_text(file_path):
    with open(file_path) as f:
        return f.read()

def main():
    if (len(sys.argv) != 2):
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    file_path = sys.argv[1]
    book_txt = get_book_text(file_path)
    book_wc = get_num_words(book_txt)
    book_characters = get_num_chars(book_txt)

    sorted_book_characters = sort_character_dict(book_characters)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {file_path}...")
    print("----------- Word Count ----------")
    print(f"Found {book_wc} total words")
    print("--------- Character Count -------")
    for x in sorted_book_characters:
        if x["char"].isalpha():
            print(f"{x["char"]}: {x["num"]}")
    print("============= END ===============")

main()
