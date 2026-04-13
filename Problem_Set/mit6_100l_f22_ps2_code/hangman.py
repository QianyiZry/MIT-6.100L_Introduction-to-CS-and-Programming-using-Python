# Problem Set 2, hangman.py
# Name:
# Collaborators:
# Time spent:

import random
import string

# -----------------------------------
# HELPER CODE
# -----------------------------------

WORDLIST_FILENAME = "words.txt"

def load_words():
    """
    returns: list, a list of valid words. Words are strings of lowercase letters.

    Depending on the size of the word list, this function may
    take a while to finish.
    """
    print("Loading word list from file...")
    # inFile: file
    inFile = open(WORDLIST_FILENAME, 'r')
    # line: string
    line = inFile.readline()
    # wordlist: list of strings
    wordlist = line.split()
    print(" ", len(wordlist), "words loaded.")
    return wordlist

def choose_word(wordlist):
    """
    wordlist (list): list of words (strings)

    returns: a word from wordlist at random
    """
    return random.choice(wordlist)

# -----------------------------------
# END OF HELPER CODE
# -----------------------------------


# Load the list of words to be accessed from anywhere in the program
wordlist = load_words()

def has_player_won(secret_word, letters_guessed):
    """
    secret_word: string, the lowercase word the user is guessing
    letters_guessed: list (of lowercase letters), the letters that have been
        guessed so far

    returns: boolean, True if all the letters of secret_word are in letters_guessed,
        False otherwise
    """
    # FILL IN YOUR CODE HERE AND DELETE "pass"
    for letter in secret_word:
        if letter not in letters_guessed:
            return False
    return True
    '''
    # 刚开始写的,也能通过测试,但稍麻烦
    if_won = True
    for letter in secret_word:
      if letter not in letters_guessed:
          if_won = False
    return if_won
    ''' 

    
def get_word_progress(secret_word, letters_guessed):
    """
    secret_word: string, the lowercase word the user is guessing
    letters_guessed: list (of lowercase letters), the letters that have been
        guessed so far

    returns: string, comprised of letters and asterisks (*) that represents
        which letters in secret_word have not been guessed so far
    """
    # FILL IN YOUR CODE HERE AND DELETE "pass"
    word_progress_list = []
    for letter in secret_word:
        if letter in letters_guessed:
            word_progress_list.append(letter)
        else:
            word_progress_list.append('*')
    return ''.join(word_progress_list)


def get_available_letters(letters_guessed):
    """
    letters_guessed: list (of lowercase letters), the letters that have been
        guessed so far

    returns: string, comprised of letters that represents which
      letters have not yet been guessed. The letters should be returned in
      alphabetical order
    """
    # FILL IN YOUR CODE HERE AND DELETE "pass"
    alphabet_str = 'abcdefghijklmnopqrstuvwxyz'
    alphabet_list = list(alphabet_str)
    for letter in letters_guessed:
        if letter in alphabet_list:
            alphabet_list.remove(letter)
    return ''.join(alphabet_list)


def letter_reveal(secret_word, available_letters):
    choose_from = ''
    for letter in secret_word:
        if letter in available_letters:
            choose_from += letter
    new = random.randint(0, len(choose_from)-1)
    revealed_letter = choose_from[new]
    return revealed_letter


def user_score(guess_nums, secret_word):
    unique_letters = ''
    for letter in secret_word:
        if letter not in unique_letters:
            unique_letters += letter
    score = guess_nums + 4 * len(unique_letters) + 3 * len(secret_word)
    return score


def hangman(secret_word, with_help):
    """
    secret_word: string, the secret word to guess.
    with_help: boolean, this enables help functionality if true.

    Starts up an interactive game of Hangman.

    * At the start of the game, let the user know how many
      letters the secret_word contains and how many guesses they start with.

    * The user should start with 10 guesses.

    * Before each round, you should display to the user how many guesses
      they have left and the letters that the user has not yet guessed.

    * Ask the user to supply one guess per round. Remember to make
      sure that the user puts in a single letter (or help character '!'
      for with_help functionality)

    * If the user inputs an incorrect consonant, then the user loses ONE guess,
      while if the user inputs an incorrect vowel (a, e, i, o, u),
      then the user loses TWO guesses.

    * The user should receive feedback immediately after each guess
      about whether their guess appears in the computer's word.

    * After each guess, you should display to the user the
      partially guessed word so far.

    -----------------------------------
    with_help functionality
    -----------------------------------
    * If the guess is the symbol !, you should reveal to the user one of the
      letters missing from the word at the cost of 3 guesses. If the user does
      not have 3 guesses remaining, print a warning message. Otherwise, add
      this letter to their guessed word and continue playing normally.

    Follows the other limitations detailed in the problem write-up.
    """
    # FILL IN YOUR CODE HERE AND DELETE "pass"
    print('Welcome to Hangman!')
    print(f'I am thinking of a word that is {len(secret_word)} letters long.')
    guess_nums = 10
    letters_guessed = []
    while guess_nums > 0:
        print('---------------------------------------------------------')
        print(f'You have {guess_nums} guessws left.')
        print(f'Available letters: {get_available_letters(letters_guessed)}')
        user_input = input('Please guess a letter: ')
        if user_input.isalpha(): # 判断输入是否为字母类
            if len(user_input) == 1: # 判断输入的字母长度是否为1
                user_input.lower()
                if user_input in secret_word: # 判断格式正确的输入是否猜中了字母
                    if user_input in letters_guessed: # 判断格式正确，且猜中了字母的输入是否已经猜过了
                        print(f"Oops! You've already guesses that letter: {get_word_progress(secret_word, letters_guessed)}")
                    else:
                        letters_guessed.append(user_input)
                        print(f"Good guess: {get_word_progress(secret_word, letters_guessed)}")
                else:
                    if user_input in letters_guessed: # 判断格式正确，但猜错了字母的输入是否已经猜过了
                        print(f"Oops! You've already guesses that letter: {get_word_progress(secret_word, letters_guessed)}")
                    else:
                        if user_input in 'aeiou': # 判断猜错的是否为元音
                            guess_nums -= 2
                        else:
                            guess_nums -= 1
                        print(f"Oops! That letter is not in my word: {get_word_progress(secret_word, letters_guessed)}")
                    letters_guessed.append(user_input)
            else:
                print(f"Oops! That is not a valid letter. Please input a letter from the alphabet: {get_available_letters(letters_guessed)}")
        elif (user_input == '!') and (with_help):
            if guess_nums >= 3:
                guess_nums -= 3
                available_letters = get_available_letters(letters_guessed)
                revealed_letter = letter_reveal(secret_word, available_letters)
                letters_guessed.append(revealed_letter)
                print(f"Letter revealed: {revealed_letter}")
                print(get_word_progress(secret_word, letters_guessed))
            else:
                print(f"Oops! Not enough guesses left: {get_word_progress(secret_word, letters_guessed)}")
        else:
            print(f"Oops! That is not a valid letter. Please input a letter fromthe alphabet: {get_available_letters(letters_guessed)}")
        if has_player_won(secret_word, letters_guessed):
            break
    if has_player_won(secret_word, letters_guessed):
        score = user_score(guess_nums, secret_word)
        print("Congratulations, you won!") 
        print(f"Your total score for this game is {score}")
    else:
        print("Sorry, you ran out of guesses. The word was else.")


# When you've completed your hangman function, scroll down to the bottom
# of the file and uncomment the lines to test

if __name__ == "__main__":
    # To test your game, uncomment the following three lines.

    secret_word = choose_word(wordlist)

    print('**************************************************')
    print(f"Secre_word is: {secret_word}")
    print('***************************************************')

    with_help = True
    hangman(secret_word, with_help)

    # After you complete with_help functionality, change with_help to True
    # and try entering "!" as a guess!

    ###############

    # SUBMISSION INSTRUCTIONS
    # -----------------------
    # It doesn't matter if the lines above are commented in or not
    # when you submit your pset. However, please run ps2_student_tester.py
    # one more time before submitting to make sure all the tests pass.
    pass

