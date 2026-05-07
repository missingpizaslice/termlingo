import random
import string
from collections import Counter

# Dict to be used for Unscramble the Sentences
uts_questions = {
        "kaypoh": "Don't kaypoh and mind your own business.",
        "chope": "Help me chope this table.",
        "cmi": "Wah this person's attitude really cmi.",
        "shag": "Today's program really damn shag sia.",
        "can or not": "Tomorrow I take leave can or not?",
        "die die must try": "This kaya toast is so tasty that you die die must try.",
        "jialat": "The weather in Singapore is really damn jialat.",
        "paiseh": "I gave him the wrong advice so I feel damn paiseh.",
        "aiyoh": "Aiyoh why you never rest if you are sick.",
        "buay tahan": "He is so stubborn until I really buay tahan him.",
        "lor": "Since he always help you then you just help him back lor.",
        "siao": "I met a siao person that keep mumbling nonsense.",
        "sabo": "He got caught because the prefect went to sabo him.",
        "lepak": "We can just lepak at a corner while waiting.",
        "cheem": "This assignment is ungraded so why you do until so cheem one?",
        "bo jio": "You plan a nice outing also bo jio me."
        }

def get_uts_question_bank_length():
    return len(uts_questions)

def uts_welcome_message():
    '''
    Displays Unscramble the Sentence (uts) main menu messages for players
    '''
    print("-" * 40)
    print("Welcome to Unscramble the Sentences!")
    print("You will be given Singlish word(s) along with other words. You have to put the words in order to form a sentence")
    print("Each displayed word can only be used once. Remember to end your sentences with the given punctuation mark for a better structure!")
    print("You have 3 attempts for each question. Type 'skip' to skip to the next question or 'exit' to quit the game.")

# def uts_choose_no_of_questions():
#     '''
#     Lets players pick the given number of questions to attempt
#     '''
#     while True:
#         uts_no_of_questions = input("Please enter the no. of questions you would like to attempt between 3, 5 & 7: ")
#         ls = ["3", "5", "7"]
#         if uts_no_of_questions in ls:
#             return int(uts_no_of_questions)
        
#         else:
#             print("Please enter only the stated numbers")
    
def uts_is_same_punctuation(ls1, ls2):
    '''
    Checks whether 'ls1' ends with the same punctuation mark as 'ls2'
    '''
    return ls1[-1] == ls2[-1]
    
def uts_is_within_list(sentence, word_list):
    '''
    Checks whether 'sentence' contains extra words that are not in 'word_list'
    '''
    # Count occurrences of each word in 'word_list' in the form of a dict {word:count}
    list_counter = Counter(word_list)

    # Count occurrences of each word in 'sentence' in the form of a dict {word:count}
    sentence_counter = Counter(sentence)
    
    # Check if each word in the sentence is in the list and does not exceed the count
    for word, count in sentence_counter.items():
        if count > list_counter[word]: 
            return False
    return True
   
def uts_is_incomplete_sentence(ls1, ls2):
    '''
    Checks whether 'ls1' contains lesser elements than 'ls2'
    '''
    return len(ls1) < len(ls2)

def uts_is_inappropriate_spacing(ls):
    '''
    Checks whether there is extra spacing within the elements of 'ls'
    '''
    return "  " in ls or " ." in ls or " ?" in ls or " !" in ls

def uts_is_correct_answer(input, answer):
    '''
    Checks whether input is the same as answer
    '''
    return input == answer

def uts_end_screen(current, total):
    '''
    Displays the end screen
    '''
    print("-" * 40)
    print("Your total score is {}/{}.".format(current, total))
    print("Game Over")
    return

def unscramble_the_sentence(questions):
    '''
    Runs the game mode 'Unscramble the Sentences'.
    '''

    sentence_dd = {}

    for i in questions:
        question = list(uts_questions.keys())[i-1]
        answer = list(uts_questions.values())[i-1]
        sentence_dd[question] = answer
    # print(sentence_dd)

    uts_points = 0 # Initialise score
    sentence_ls = list(sentence_dd.items()) # Convert dict to list of tuples containing key-value pairs
    qns = 1 # Initialise question number

    # print(sentence_ls)
    uts_welcome_message()

    # uts_no_of_questions = uts_choose_no_of_questions()

    for singlish_word, sentence in sentence_ls[0:len(questions)]:

        # Initialise attempts to be 3
        attempts = 3
        # Makes a copy of sentence and assign it to ref_sentence
        ref_sentence = sentence[:] 

        # Checks for punctuations in ref_sentence
        for punc in ".?!": 
            # Adds a space to punctuation to separate from words and allow splitting
            ref_sentence = ref_sentence.replace(punc, " " + punc) 

        # Converts ref_sentence to a list of words and assign to split_sentence
        split_sentence = ref_sentence.split() 
        
        # Converts first word to lowercase so it is not obvious to players that it is the first word
        if split_sentence[0] != "I":
            split_sentence[0] = split_sentence[0].lower() 
        
        # Shuffles the words within split_sentence
        random.shuffle(split_sentence)
        # Assign variable meant for given words (excluding key words)
        given_split_sentence = []

        for i in range(len(split_sentence)):
            # Swaps punctuation element so that it is the last element
            if split_sentence[i] in string.punctuation:
                split_sentence[i], split_sentence[-1] = split_sentence[-1], split_sentence[i]

            # Assigns non-key words to the list 'given_split_sentence'
            if split_sentence[i] not in singlish_word:
                given_split_sentence.append(split_sentence[i])

        print("-" * 40)
        print("\n"+str(qns)+") Form a sentence using the given words below and the keyword(s):", singlish_word)
        # Display elements in split_sentence as spaced out string of words
        print("Words: {}".format(", ".join(given_split_sentence[:-1]))) 
        # Tells player the punctuation to end their input with
        print("The sentence should end with: '{}'".format(given_split_sentence[-1]))
        # Increment for question number
        qns += 1

        while attempts > 0:

            # Receives player's input
            guess = input("\nEnter your guess (Attempts left: {}): ".format(attempts))
            guess_ls = guess[:]
            # Checks for punctuations in guess_ls before separating it from a word
            for punc in ".?!":
                guess_ls = guess_ls.replace(punc, " " + punc)
            
            # Converts string to list of lower case strings
            guess_ls = guess_ls.lower().split() 
            split_sentence_lower = ref_sentence.lower().split()
        
            if guess == "exit":
                print("Exiting the game. Thank you for playing!")
                return
            
            elif guess == "skip":
                print("The correct sentence was: {} \nMoving to the next one.".format(sentence))
                break
            
            # Checks if player ends sentence with given punctuation mark
            elif not uts_is_same_punctuation(guess_ls, split_sentence):
                print("Invalid input. Please end your sentence with the given punctuation.")
                continue

            # Checks if player uses only the given words and the correct amount
            elif not uts_is_within_list(guess_ls, split_sentence_lower):
                print("Invaid input. The sentence contains unlisted or excessive words / punctuation.")
                continue

            # Checks if player used all the given words
            elif uts_is_incomplete_sentence(guess_ls, split_sentence):
                print("Invalid input. Please guess using all the given words with appropriate spacing.")
                continue

            # Checks if player inputted appropriate spacing (single space)
            elif uts_is_inappropriate_spacing(guess):
                print("Invalid input. Please guess using all the given words with appropriate spacing.")
                continue
            
            # Checks if player inputted the correct answer, displays the outcome and changes the score / attempts accordingly
            if uts_is_correct_answer(guess.lower(), sentence.lower()):
                print("Correct guess!")
                uts_points += 1
                break

            else:
                print("Incorrect guess. Please try again")
                attempts -= 1

        # Shows the answer when player runs out of attempts        
        else:
            print("Out of attempts! The correct sentence was: {}".format(sentence))
            
    # Displays the end screen
    uts_end_screen(uts_points, len(questions))
    
# qns = [1,2,3,4]

# Calls the game mode Unscramble the Sentences
# unscramble_the_sentence(qns)