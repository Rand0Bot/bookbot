

def get_num_words(text):
    words = text.split()
    return len(words)

def get_chars_dict(text):
    text_count = {}
    for char in text:
        char = char.lower()
        if char in text_count:
            text_count[char] += 1
        else:
            text_count[char] = 1
    return text_count

def sort_on(char_tuple: tuple[str, int]) -> int:
    return char_tuple[1]

def chars_dict_to_sorted_list(text_count: dict[str, int]):
    text_list = []
    for name in text_count:
        value = text_count[name]
        text_list.append((name, value))
    


        chars_dict_sorted = sorted(text_list, reverse=True, key=sort_on)

    return chars_dict_sorted



