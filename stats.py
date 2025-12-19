def get_book_text(path):
    with open(path) as f:
        file_contents = f.read()
    return file_contents


def analyze_words(text):
    count = 0
    for word in text.split():
        count += 1
    return count


def count_chars(text):
    char_dict = {}
    for character in text:
        key = character.lower()
        char_dict[key] = char_dict.get(key, 0) + 1
    return char_dict


def sort_on(items):
    return items["num"]


def sort_chars(chars):
    dict_list = []
    for char in chars:
        dict_list.append({"char": char, "num": chars[char]})
    dict_list.sort(reverse=True, key=sort_on)
    return dict_list
