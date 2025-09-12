from stats import *
import sys
def main():
    if len(sys.argv)!=2:
        print(f"Expecting two arguments, {len(sys.argv)} given\nUsage: python3 main.py <path_to_book>")
        sys.exit(1)
    else:
        total_w = count_words(get_book_text(sys.argv[1]))
        total_c = count_chars(get_book_text(sys.argv[1]))
        sortd_c = sorter(total_c)
    try:
        print(f"Found {total_w} total words")
        for pair in sortd_c:
                na = pair["name"]
                nu = pair["num"]
                if (na.isalpha()==True):
                        print(f"{na}: {nu}")
    except UnboundLocalError as ULE:
        pass
main()

