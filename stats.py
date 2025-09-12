def get_book_text(filepath):
    with open(filepath) as book:
        contents = book.read()
    return contents
def count_words(text):
    word_list = text.split()
    word_count = len(word_list)
    return word_count
def count_chars(text):
    char_count = {}
    for char in text.lower():
        if (char not in char_count):
            char_count[char] = 0
        char_count[char] += 1
#    char_list.sort(reverse=True,key=sorter)
    return char_count
def sorter(dict):
    char_list = []
    for key in dict:
        temp_dict = {}
        temp_dict["name"] = key
        temp_dict["num"] = dict[key]
        char_list.append(temp_dict)
    char_list.sort(reverse=True,key=sort_key)
    return char_list
def sort_key(dict):
    return dict["num"]
