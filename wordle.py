import random


def case_insensitivity(x):
    word_perfect = ''
    upper_alpha = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L',
                   'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    lower_alpha = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l',
                   'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
    case_index = 0
    for letter in x:
        uppercase_index = 0
        uppercase_found = False
        while uppercase_found == False and uppercase_index < 26:
            if upper_alpha[uppercase_index] == letter:
                case_index = case_index + 1
                uppercase_found = True
                break
            uppercase_index = uppercase_index + 1
        if uppercase_found == False:
            lower_case_index = 0
            for lower_letter in lower_alpha:
                if lower_letter == letter:
                    x[case_index] = upper_alpha[lower_case_index]
                    case_index = case_index + 1
                lower_case_index = lower_case_index + 1
    for letter in x:
        word_perfect = word_perfect + letter
    return word_perfect


def alphabet_checker(x):
    letter_display = ''
    for letter in x:
        true_letters_left = []
        letter_index = 0
        while letter_index < len(letters_available):
            if letter == letters_available[letter_index]:
                letter_index = letter_index + 1
                continue
            else:
                true_letters_left.append(letters_available[letter_index])
                letter_index = letter_index + 1
        letters_available.clear()
        letters_available.extend(true_letters_left)

    for letter in letters_available:
        letter_display = letter_display + letter + ' '
    print()
    print(letter_display)
    print()
    print(f'Guess the word, {guesses_left} guess(es) left: {word_print}')


def random_word_process():  # The process used to generate a random word
    word_list = ['HONEY', 'BROAD', 'AISLE', 'DEBIT', 'DRAWN', 'OWNER', 'WIDEN', 'STERN', 'FAINT', 'CAMEL',
                 'MUSHY', 'SPOUT', 'FLUNK', 'DELAY', 'STORM', 'BRACE', 'ACORN', 'MEDIC', 'OUNCE', 'LOWER', 'SCALE',
                 'SHOUT', 'SUPER', 'FERAL', 'APPLE', 'HELLO', 'GHOST', 'WORDS', 'LEMON', 'MELON', 'GRAPE', 'PAIRS', 'PEERS',
                 'PEARS', 'SHIRT', 'SHOES', 'WATER', 'FROGS', 'HORSE', 'TREES', 'TRAIN', 'DEEDS', 'BRAIN', 'FRAME', 'BLAME',
                 'SMILE', 'TEETH', 'PLEAD', 'SEEDS', 'QUITE', 'FLYER', 'PHONE', 'SHORT', 'SHAKE']
    random_word_index = int(random.random() * len(word_list))
    word_to_guess = list(word_list[random_word_index])
    return word_to_guess


def incorrect_process():  # the process done to generate clues since the words do not match
    checking_index = 0
    for letter in guess:
        if letter == word_to_guess[checking_index]:
            word_status[checking_index] = letter
        else:
            found = False
            for letter2 in word_to_guess:
                if letter == letter2:
                    found = True
                    word_status[checking_index] = '!'
                # the number of redundancy in the given word
                repeats_given = [x for x in word_to_guess if x == letter]
                repeats_unique_guess = 0
                repeats_unique_guess_index = 0
                # Checks how many times element repeated without matching anything
                for x in guess[:checking_index+1]:
                    if x == letter and x != word_to_guess[repeats_unique_guess_index]:
                        repeats_unique_guess = repeats_unique_guess + 1
                    repeats_unique_guess_index = repeats_unique_guess_index + 1
                true_matches = 0  # the number of true matches in the word
                true_match_index = 0
                for x in word_to_guess:
                    # checks if both the letters matched and is the desired letter to check
                    if x == guess[true_match_index] and x == guess[checking_index]:
                        true_matches = true_matches + 1
                    true_match_index = true_match_index + 1
                if len(repeats_given) - repeats_unique_guess - true_matches < 0:
                    found = False
            if found == False:
                word_status[checking_index] = '?'
        checking_index = checking_index + 1


def word_length_checker_process():
    word_length_check = False
    while word_length_check == False:
        user_input = case_insensitivity(list(input()))
        if user_input == 'ALPHABET':
            alphabet_checker(guess)
            continue
        if len(list(user_input)) == 5:
            word_length_check = True
            return list(user_input)
        else:
            print()
            print('The word you inputted is out of range. Please try again: ')


print('Type "RANDOM" if you want to generate a random word or type "PLAYER" if you want a different player to provide the word:')
loop = False
while loop == False:
    game_type = case_insensitivity(list(input()))
    if game_type == 'RANDOM':
        word_to_guess = random_word_process()
        break
    if game_type == 'PLAYER':
        print()
        print('Please enter a word for the player to guess:')
        word_to_guess = word_length_checker_process()
        break
    else:
        print()
        print('Invalid Response. Please input your choice again.')

start = True
while start == True:
    guess = ' '
    letters_available = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K',
                         'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    print()
    print('How many guesses allowed would you like? Please input a number (Input "6" if you want the default game difficulty):')
    no_of_guesses = int(input())
    current_guess_index = 0
    guesses_left = no_of_guesses
    word_status = ['-', '-', '-', '-', '-']
    guess_status = False
    print()
    print('You may type the word "ALPHABET" at any point in the guessing stage to view the letters that have not yet been guessed')
    while current_guess_index <= no_of_guesses - 1 and guess_status == False:
        word_print = ''
        for e in word_status:
            word_print = word_print + e
        print()
        print(f'Guess the word, {guesses_left} guess(es) left: {word_print}')
        guess = word_length_checker_process()

        if guess == word_to_guess:
            guess_status = True
            break
        incorrect_process()
        current_guess_index = current_guess_index + 1
        guesses_left = guesses_left - 1
    if guess_status == False:
        print()
        print('SORRY, YOU LOSE!')
    else:
        print()
        print('Congratulations! You Win!')
    print()
    print('Please let a different player enter another word if you wanna play again, or type in "RANDOM" for a random word.')
    print('Type in "QUIT" if you wanna exit the program: ')
    word_length_check = False
    while word_length_check == False:
        response = case_insensitivity(list(input()))
        if response == 'QUIT':  # BROAD
            start = False
            break
        elif response == 'RANDOM':
            word_to_guess = random_word_process()
            break
        else:
            if len(response) == 5:
                word_length_check = True
            else:
                print('The word you inputted is out of range. Please try again: ')
    if word_length_check == True:
        word_to_guess = list(response)
        continue
