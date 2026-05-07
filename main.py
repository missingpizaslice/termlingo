import random
from maryann import definition_questions, get_definition_qn_bank_length
from jaryl import fill_in_the_blanks, get_fitb_qn_length
from anna import hangman_game, hangman_qn_bank_length
from kelven import get_uts_question_bank_length, unscramble_the_sentence
from nic import run_mcq, get_mcq_qn_length

# starts new game
def main():
    start_game = input("Hello, would you like to start a new game? (any key to start, press exit to quit): ")
    if start_game.lower() == "exit":
        print("Goodbye!")
    else:
        print("Great! Let's start!")
        print("-" * 40)
        new_game()

# allow user to select game mode
def new_game():
    gamemode = input("Please select the type of game you would like to play: \n 1. Fill in the Blanks \n 2. Multiple choice \n 3. definitions \n 4. unscramble the sentence \n 5. hangman \n 6. exit \n Answer: ")
    if gamemode == "1":
        # fill in the blanks
        questions = get_questions(gamemode)
        # print("questions before passing in to gamemode: ", questions)
        fill_in_the_blanks(questions)
    elif gamemode == "2":
        # multiple choice
        questions =  get_questions(gamemode)
        # print(questions)
        # print("This is multiple choice")
        run_mcq(questions)
    elif gamemode == "3":
        # definitions
        questions = get_questions(gamemode)
        # print(questions)
        # print("This is fill in the blank")
        definition_questions(questions)
    elif gamemode == "4":
        # rearrange_sentence()
        questions = get_questions(gamemode)
        # print(questions)
        # print("This is rearrange the sentence")
        unscramble_the_sentence(questions)
    elif gamemode == "5":       # only do if we have the time to implement
        # hangman()
        questions = get_questions(gamemode)
        # print(questions)
        # print("This is hangman!")
        hangman_game(questions)
    elif gamemode == "6":
        # quit the program
        print("Quitting...")
        return None
    else:
        print("Invalid input. Please try again.")
        new_game()

    another_round = input("would you like to play again? (any key to start again, type exit to quit): ")

    if another_round.lower() == "exit":
        print("Goodbye!")
        return None
    else:
        print("Great! Let's start!")
        print("-" * 40)
        new_game()

# generates random list of questions based on game mode user selected
def get_questions(gamemode):
    gamemode = gamemode
    # print("current gamemode:", gamemode)
    # get the length of the question bank for the gamemode user selected
    if gamemode == "1":
        question_bank_length = get_fitb_qn_length()
    elif gamemode == "2":
        question_bank_length = get_mcq_qn_length()
    elif gamemode == "3":
        question_bank_length = get_definition_qn_bank_length()
    elif gamemode == "4":
        question_bank_length = get_uts_question_bank_length()
    elif gamemode == "5":
        question_bank_length = hangman_qn_bank_length()
    
    # get the number of questions user wants to answer
    print("-" * 40)
    quiz_length = input("How many questions would you like to answer? (1 - {}): ".format(question_bank_length))
    # check if user input is valid
    if quiz_length.isdigit() and 1 <= int(quiz_length) <= int(question_bank_length):
        # generates the question bank to be used for the quiz
        if gamemode == "1":
            # print("get_fitb_qn_length():", get_fitb_qn_length())
            # print("quiz_length:", quiz_length)
            questions = random.sample(range(0, get_fitb_qn_length()), int(quiz_length))
        elif gamemode == "2":
            questions = random.sample(range(0, get_mcq_qn_length()), int(quiz_length))
        elif gamemode == "3":
            questions = random.sample(range(0, get_definition_qn_bank_length()), int(quiz_length))
        elif gamemode == "4":
            questions = random.sample(range(0, get_uts_question_bank_length()), int(quiz_length))
        elif gamemode == "5":
            questions = random.sample(range(0, hangman_qn_bank_length()), int(quiz_length))
        return questions
    # if user input not valid, prompt user to try again
    else:
        print("We don't have that many questions! Please try again.")
        # print("the current gamemode is:", gamemode)
        questions = get_questions(gamemode)
        return questions

main()