# Chapter 3 L 1


def get_book_text(filepath_input): 
    with open(filepath_input) as f: 
        filecontent = f.read()
    return filecontent


def count_booktext_words(book_text) : 
    words_arr = book_text.split();
    total_words = len(words_arr)
    return total_words


def count_chars_in_booktext(book_text): 
    chars_dict = {}
    for char in book_text: 
        char = char.lower()
        if char in chars_dict: 
            chars_dict[char] += 1
        else : 
            chars_dict[char] = 1
    return chars_dict


def sort_on(dict):
    key_name = list(dict.keys())[0]
    return dict[key_name]


def add_dict_to_arr(chars_count_dict):
    dict_arr = []
    for key in chars_count_dict: 
        dict_arr.append({key: chars_count_dict[key]})
    
    dict_arr.sort(key=sort_on)
    return dict_arr

def print_chars_count(chars_count_list): 
    for dict in chars_count_list: 
        key = list(dict.keys())[0]
        if key.isalpha() : 
            print(f"{key}: {dict[key]}")

def print_report(words_count, chars_count_list): 
    print("============ BOOKBOT ============")
    print("Analyzing book found at books/frankenstein.txt...")
    print("----------- Word Count ---------")
    print(f"Found {words_count} total words")
    print("--------- Character Count -------")
    print_chars_count(chars_count_list)
    print("============= END ===============")
