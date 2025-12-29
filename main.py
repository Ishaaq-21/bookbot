from stats import count_booktext_words, count_chars_in_booktext, add_dict_to_arr, print_report


def get_book_text(filepath_input): 
    with open(filepath_input) as f: 
        filecontent = f.read()
    return filecontent



def main() : 
    filecontent = get_book_text("./books/frankenstein.txt")
    words_count = count_booktext_words(filecontent)
    chars_count_dict = count_chars_in_booktext(filecontent)
    sorted_dict_arr = add_dict_to_arr(chars_count_dict)
   
    print_report(words_count, sorted_dict_arr)



main()