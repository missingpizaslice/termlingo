# Fill in the blanks
# Questions will be sentences with blanks
# Function takes in list of random integers from main function, the list determines the questions chosen
# Function runs the whole game mode, from validation of inputs, to generating questions (function should include dictionary of questions), 
# keeps track of score (correct = 1 pt, wrong = 0 pt)

fitb_questions = [
        # sample dictionary {"question": , "answer": }
        # blanks in the question are denoted with _ and #
        {"question": "Don't _#____#_, this issue is between me and my girlfriend.", "answer": "kaypoh" },
        {"question": "Help me _#____#_ seat eh, I later come find you.", "answer": "chope"},
        {"question": "Wah this car _#____#_ man, the aircon not even working", "answer": "cmi"},
        {"question": "_#____#_ sia, I still need to do 10 more projects", "answer": "shag"},
        {"question": "Can you help me with my homework, _#____#_?", "answer": "can or not"},
        {"question": "This chicken rice is so tasty, must be top 10 in Singapore. You _#____#_.", "answer": "die die must try"},
        {"question": "The table service here damn _#____#_, 20 minutes already still haven't serve water.", "answer": "jialat"},
        {"question": "_#____#_, I stepped on your foot by accident.", "answer": "paiseh"},
        {"question": "_#____#_ so late already still not home, better call MeiMei check her whereabouts.", "answer": "aiyoh"},
        {"question": "This weather _#____#_, everyday so hot until my skin want fall off already.", "answer": "buay tahan"},
        {"question": "You win _#____#_, everything I say you also don't listen, go solve this problem yourself!", "answer": "lor"},
        {"question": "_#____#_ lang, I didn't even touch her, she go punch me.", "answer": "siao"},
        {"question": "Don't _#____#_ leh, I also never tell teacher you copy answer.", "answer": "sabo"},
        {"question": "Want to _#____#_ at my house? I got some new games for you to try.", "answer": "lepak"},
        {"question": "Why your presentation so _#____#_, rubrics say just want a brief summary of project.", "answer": "cheem"},
        {"question": "Go club with so many chiobu _#____#_?", "answer": "bo jio"}
    ]

def get_fitb_qn_length():
    return len(fitb_questions)

# Function to update score, only used when correct
def score_counter(score):
        score += 1
        return score
    
# Function to validate user inputs
def is_answer_valid(user_ans1):
    # function takes in user answer 
    # and checks if its a string, no special characters, numbers
    # clean up user answer, remove spaces at the ends
    user_ans1 = user_ans1.strip()
    # Check if answer is blank
    if (user_ans1 == ""):
        return False
    # Check answer to only have alphabets and space
    elif all(character.isalpha() or character.isspace() for character in user_ans1):
        return True
    else:
        return False

    
# Function to check answer
def is_correct_answer(question_dict, user_ans2):
    # function takes in current question as dict and user answer
    # clean up user answer, remove spaces at the ends, make it lowercase
    user_ans2 = user_ans2.strip()
    user_ans2 = user_ans2.lower()
    real_answer = question_dict["answer"]
    real_answer = real_answer.lower()
    real_answer = real_answer.strip()

    # returns True if answer is correct
    if (user_ans2 == real_answer):
        #print("true")
        return True
    # else False
    else:
        #print("false")
        return False

# Function to display correct answer
def display_answer(current_q):
    # Function takes in current question,
    # replace 'blank' parts of the question with correct answer
    before_blank, blank, after_blank = current_q["question"].split("#")
    # prints question with correct answer in blank
    print(before_blank + current_q["answer"] + after_blank)
        

# Function to generate comments for final score
def comment_onscore(score, ls_random_question1):
    if score >= 0.5*len(ls_random_question1):
        print("Great job! You scored {} out of {}.".format(score,len(ls_random_question1)))
    if score < 0.5*len(ls_random_question1):
        print("Better luck next time! You scored {} out of {}.".format(score,len(ls_random_question1)))

# Function to run gamemode
def fill_in_the_blanks(ls_random_question):
    # Create a list of dictionaries for fill in the blank questions
    # Each dictionary is a question, key is question, value is answer (will only contain alphabets and spaces)
    # Current question count: 16

    # Welcome user to gamemode
    print("-" * 40)
    print("Welcome to Fill in the Blanks!")
    #Explain how to answer questions
    print("Fill in the blanks with a suitable singlish word you know!")
    print("-" * 40)

    
    # -------------------------------
    #       Start of gamemode
    # -------------------------------

    # Set score at zero
    fitb_score = 0
    # Set question number at 1
    current_question_num = 1

    #Print questions
    for question_index in ls_random_question:
        current_question = fitb_questions[question_index-1]
        print("Question {}".format(current_question_num))
        current_question_num += 1
        for letter in current_question["question"]:
            if letter != "#":
                print(letter,end="")
        print()
        
        # Ask user for answer
        user_answer = input("\nPlease type in your answer type 'exit' to quit or 'skip' to move to the next question: ")
            
        # Validate user inputs
        while is_answer_valid(user_answer) == False:
            # Ask user for another answer
            user_answer = input("Invalid answer, Your answer should be a word.\nPlease type in your answer type 'exit' to quit or 'skip' to move to the next question: ")

        if user_answer == "exit":
            return
        elif user_answer == "skip":
            continue
        # Check if answers are correct
        elif is_correct_answer(current_question, user_answer):
            print()
            print("(O) You've got it right!")
            print("-" * 40 + "\n")
            fitb_score = score_counter(fitb_score)
            # print("Your current score is: {}".format(fitb_score))
            # print()
        # If user gave wrong answer, show correct answer
        else:
            print()
            print("(X) You've got it wrong.\nHere's the right answer: ")
            display_answer(current_question)
            print("-" * 40 + "\n")
            # print()
            # print("Your current score is: {}".format(fitb_score))
            # print()

    # Show user final score
    comment_onscore(fitb_score, ls_random_question)

#Test Case here
# ls_random_question = [5]
# fill_in_the_blanks(ls_random_question)