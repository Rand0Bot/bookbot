from stats import get_num_words, get_chars_dict, chars_dict_to_sorted_list
import sys


def main():

    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    
    book_path = sys.argv[1]
    text = get_book_text(book_path)
    num_words = get_num_words(text)

    num_chars = get_chars_dict(text)
    sorted_list = chars_dict_to_sorted_list(num_chars)
    print_report(book_path, num_words, num_chars)

def get_book_text(path):
    with open(path) as f:
        return f.read()

def print_report(book_path, num_words, num_chars):
    word_count = num_words
    sorted_list = chars_dict_to_sorted_list(num_chars)

    print(f"============ BOOKBOT ============")
    print("Analyzing book found at ", book_path)
            # prints the header and book location


    print("----------- Word Count ---------")
    print(f"Found {word_count} total words")
            # prints the word count for the book


    print("--------- Character Count -------")


    for item in sorted_list:
        if item[0].isalpha():
            print(f"{item[0]}: {item[1]}")
                    # loops through sorted list and prints each character and the amount of times it shows up 


    print("============= END ===============")




    
main()
