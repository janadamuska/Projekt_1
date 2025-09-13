#Texts
TEXTS = [
    '''Situated about 10 miles west of Kemmerer,
    Fossil Butte is a ruggedly impressive
    topographic feature that rises sharply
    some 1000 feet above Twin Creek Valley
    to an elevation of more than 7500 feet
    above sea level. The butte is located just
    north of US 30 and the Union Pacific Railroad,
    which traverse the valley.''',
    '''At the base of Fossil Butte are the bright
    red, purple, yellow and gray beds of the Wasatch
    Formation. Eroded portions of these horizontal
    beds slope gradually upward from the valley floor
    and steepen abruptly. Overlying them and extending
    to the top of the butte are the much steeper
    buff-to-white beds of the Green River Formation,
    which are about 300 feet thick.''',
    '''The monument contains 8198 acres and protects
    a portion of the largest deposit of freshwater fish
    fossils in the world. The richest fossil fish deposits
    are found in multiple limestone layers, which lie some
    100 feet below the top of the butte. The fossils
    represent several varieties of perch, as well as
    other freshwater genera and herring similar to those
    in modern oceans. Other fish such as paddlefish,
    garpike and stingray are also present.'''
]

# Splitting texts

def split_texts(texts)-> tuple:
    '''Splits a list of texts into three separate variable'''
    text_1, text_2, text_3 = texts[0], texts[1], texts[2]
    return text_1, text_2, text_3

# Calling function split_texts
text_1, text_2, text_3 = split_texts(TEXTS)

#Login
users = {
    "bob": "123",
    "ann": "pass123",
    "mike": "password123",
    "liz": "pass123"
}

def membership(username, password):
    '''Verifies user credentials and prints a welcome message or exits the program'''
    if users.get(username) == password:
        print(f"Welcome to the app, {username}.\nWe have 3 texts to be analyzed.")
    else:
        print("unregistered user, terminating the program..")
        exit()

    # User login input
username_input = input("Insert username: ")
password_input = input("Insert password: ")

    # Calling function membership
membership(username_input, password_input)

#Text Analysis functions

from collections import Counter

def word_count(text):
    '''Counts the total number of words in the text.'''
    words = text.split()
    return len(words)

def word_count_first_letter_upper(text):
    '''Counts the number of words that start with an uppercase letter.'''
    words = text.split()
    total_count = 0
    for word in words:
        if word and word[0].isupper():
            total_count += 1
    return total_count

    
def word_count_upper(text) -> int:
    '''Counts the number of words that are entirely uppercase.'''
    words = text.split()
    total_count = 0
    for word in words:
        if word.isupper():
            total_count += 1
    return total_count

def word_count_lower(text) -> int:
    '''Counts the number of words that are entirely lowercase.'''
    words = text.split()
    total_count = 0
    for word in words:
        if word.islower():
            total_count += 1
    return total_count

def num_count(text) -> int:
    '''Counts how many numeric strings are present in the text.'''
    words = text.split()
    total_count = 0
    for word in words:
        if word.isdigit():
            total_count += 1
    return total_count
    
def num_sum(text) -> int:
    '''Calculates the sum of all numeric strings found in the text.'''
    words = text.split()
    total_sum = 0
    for word in words:
        if word.isdigit():
            total_sum += (int(word))
    return total_sum

def occurrences(text) -> int:
    '''Creates a dictionary showing how many words of each length appear in the text.'''
    word_len = Counter(len(word) for word in text.split())
    return(dict(word_len))

def text_analysis(text):
    '''Calling separate functions a prints output.'''
    print(f"There are {word_count(text)} words in the selected text.")
    print(f"There are {word_count_first_letter_upper(text)} titlecase words.")
    print(f"There are {word_count_upper(text)} uppercase words.")
    print(f"There are {word_count_lower(text)} lowercase words.")
    print(f"There are {num_count(text)} numeric strings.")
    print(f"The sum of all the numbers {num_sum(text)}")
    
    word_len = occurrences(text)
    print(f"{'LEN':<5} {'OCCURRENCES':<20} {'NR.'}")
    for length in sorted(word_len):
        w_number = word_len[length]
        stars = '*' * w_number
        print(f"{length:<5} {stars:<20} {w_number}")

#Text choice

choice = input("Enter a number btw. 1 and 3 to select:")

if choice in ["1", "2", "3"]:
    selected_text = TEXTS[int(choice) - 1]
    text_analysis(selected_text)
else:
    print("Unvalid choice, enter a number btw. 1 and 3.")