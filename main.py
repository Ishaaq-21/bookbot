from stats import count_booktext_words, count_chars_in_booktext, add_dict_to_arr, print_report, get_book_text
import sys





def main() : 
    if len(sys.argv) != 2 :
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1) 

    filecontent = get_book_text(sys.argv[1])
    words_count = count_booktext_words(filecontent)
    chars_count_dict = count_chars_in_booktext(filecontent)
    sorted_dict_arr = add_dict_to_arr(chars_count_dict)
   
    print_report(words_count, sorted_dict_arr)



main()