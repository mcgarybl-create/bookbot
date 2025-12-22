def get_num_words(book):
    text = get_book_text(book)
    words = text.split()
    return len(words)
    
def get_book_text(file):
    with open(file) as f:
        file_contents = f.read()
    return file_contents
    
def character_count(book):
    text = get_book_text(book)
    words = text.split()
    char_dict = {}
    for word in words:
        for letter in word:
            low_letter = letter.lower()
            if low_letter in char_dict:
                char_dict[low_letter] += 1
            else:
                char_dict[low_letter] = 1
    return char_dict
    
def sort_letters(letter_dict):
    only_letters = {}
    for letter in letter_dict:
        if letter.isalpha():
            only_letters[letter] = letter_dict[letter]
        else:
            continue
            
    sorted_dict = dict(sorted(only_letters.items(), key=lambda x: x[1], reverse=True))
    return sorted_dict
    
    
def book_report(file):
    text = get_book_text(file)
    sorted_count = sort_letters(character_count(file))
    print("======================= BOOKBOT =======================")
    print("Analyzing book found at " + file)
    print("----------------- Word Count -----------------")
    print("Found " + str(get_num_words(file)) + " total words")
    print("-------------- Character Count --------------")
    for count in sorted_count:
        print(count + ": " + str(sorted_count[count]))
    print("================ END ================")