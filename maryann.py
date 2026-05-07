singlish_words = {"Atas": "To be posh or of high social status",
                  "Act blur":"To play the innocent card or act ignorant", 
                  "Agak agak":"rough estimate", 
                  "Aiyoh":"expression of surprise, and/or annoyance ", 
                  "Alamak":"“oh my gosh” or “oh man”",
                  "Arrow":"To dump a task on someone else, rather than complete it yourself", 
                  "Bo chap": "referring to someone indifferent", 
                  "Bo jio":"not getting an invitation", 
                  "Bo liao": "Feeling bored or idle like there’s nothing better to do", 
                  "Boleh":"can or possible", 
                  "Can or not?": "A way of asking if something is possible or can be achieved",
                  "Catch no ball":"To be absolutely clueless",
                  "Cheem":"Something that has you dumbfounded, perplexed, bewildered or confused",
                  "Chiong":"To rush, to hurry, or to give your all to complete something",
                  "Chope":"To reserve a place or call dibs on something",
                  "CMI":"cannot make it",
                  "Come, I clap for you":"A sarcastic way of praising someone",
                  "Diam":"used to tell someone to shut up",
                  "Die die must try":"express something so good that you have to try it – no matter what",
                  "Eh":"A way to address people or get their attention",
                  "Eye power":"Someone who doesn’t extend help. Instead, they just stand around and stare as if their eyes can offer assistance",
                  "Geh kiang":"Someone who acts rashly and without thought",
                  "Huat":"to prosper",
                  "Jialat":"Basically, nothing’s going your way",
                  "Kaypoh": "To be a busybody",
                  "Kiasu":"A fiercely competitive spirit",
                  "Lah":"used to emphasise the sentence or word before",
                  "Leh":"when you’re unsure about something – it’s more like a question",
                  "Lepak":"Chilling without a care in the world or loitering around aimlessly",
                  "Lobang":"Tips, clues, opportunities or deals",
                  "Lor":"It holds a sense of resignation and finality",
                  "Makan":"eat",
                  "Nia":"often used to belittle someone",
                  "Own time own target":"To do things at your own pace",
                  "Paiseh":"A Hokkien term for being embarrassed or shy",
                  "Pang she":"To stand someone up or to cop out",
                  "Ponteng":"playing truant",
                  "Sabo":"A shortened version of the word sabotage",
                  "Shag":"To feel physically tired or exhausted",
                  "Shiok":"Fantastic, or to convey feelings of satisfaction and pleasure",
                  "Sian":"Experiencing boredom, a lack of enthusiasm or just being tired of life",
                  "Siao":"crazy",
                  "Spoil market":"overachieving. This is someone who has raised the bar so high that no one can compete",
                  "Steady":"agreeing with someone, giving them praise or being in a romantic relationship with a partner",
                  "Swee":"A compliment to describe something as beautiful or perfect",
                  "Buay tahan": "When you can’t tolerate something",
                  "Dabao":"The Singlish equivalent of takeaway",
                  "Tolong":"A cry for help",
                  "Ulu":"Somewhere secluded and inaccessible",
                  "Wayang":"describe someone who’s being fake",
                  "White horse":"child of an influential or powerful person",
                  "Yaya papaya":"describe someone who is arrogant or loves to show off",
                  "Zhng":"To modify, embellish, or redecorate"}

#spelling

#introduction and welcome message 
def welcome_message():
    
    welcome = "Welcome to the fill in the definitions questionare!"
    introduction = "fill in the blacks according to what is the singlish word use for a type of phrase or meaning."
    break_function = "Any time you want to discontinue for the question, type 'skip'"
    
    return welcome, introduction, break_function

#counter for points



# singlish_words_1 = {"Atas": "To be posh or of high social status",
#                   "Aiyoh":"expression of surprise, and/or annoyance ", 
#                   "Alamak":"“oh my gosh” or “oh man”",
#                   "Boleh":"can or possible", "Dabao":"The Singlish equivalent of takeaway",
#                   "Chiong":"To rush, to hurry, or to give your all to complete something",
#                   "Chope":"To reserve a place or call dibs on something",
#                   "CMI":"cannot make it",
#                   "Kiasu":"A fiercely competitive spirit",
#                   "Sian":"Experiencing boredom, a lack of enthusiasm or just being tired of life",
#                   "Shag":"To feel physically tired or exhausted",
#                   "Shiok":"Fantastic, or to convey feelings of satisfaction and pleasure",}

def get_definition_qn_bank_length():
    return len(singlish_words)

def definition_questions(questions):
    # Call the function to get the values
    welcome, introduction, break_function = welcome_message()

    print("-" * 40)
    print(welcome)
    print(introduction)
    print(break_function)
    print("-" * 40)

    questions = questions
    singlish_words_1 = {}
    true_points = 0
    counter = 0 
    incorrect_answers = 0
    #ask the user the question 5 times 
    #code it in a way where the user will get the same question if they get it wrong 
    
    #populate the singlish_words_1 with the questions
    # print("the questions are ", questions)
    for element in questions:
        # print(element)
        question = list(singlish_words.values())[element - 1]
        answer = list(singlish_words.keys())[element - 1]
        # print("--------------")
        # print(question)
        # print(answer)
        singlish_words_1[answer] = question

    #loop over all the questions 
    while counter < len(singlish_words_1):
        # print(incorrect_answers)

        print("Phrase meaning:", list(singlish_words_1.values())[counter])
        #User input 
        correct_or_not = input("Your answer: ")
        capitalized_control = correct_or_not.capitalize() 
        no_white_space = capitalized_control.strip() 
            
        #checking if its correct 
        if no_white_space == list(singlish_words_1.keys())[counter]:
        #updating the points for correct 
            true_points = true_points + 1 
            print("The word {}, is correct!".format(no_white_space))
            print("-" * 40)
            counter = counter + 1
            incorrect_answers = 0
        #if user dont know the answer, can skip to the next question 
        #ensure there is no uppercase problem
        elif no_white_space.lower() == "skip":
            counter = counter + 1
            print("Skipping to the next question")
            incorrect_answers = 0
        #if the answer is incorrect 
        else: 
            print("That's incorrect. Please try again.")
            incorrect_answers = incorrect_answers + 1
            if incorrect_answers > 3:
                counter = counter + 1
                incorrect_answers = 0
                print("incorrect attempts: ", counter)
            elif incorrect_answers > 2:
                print("Hint: The word starts with a {}".format(list(singlish_words_1.keys())[counter][0]))
            

    print("Your total score is {}/{}".format(true_points,len(singlish_words_1)))
    return "Game Over"


    #after 2 times, a hint will appear. 
    #if false_points > 2:
        #make another dictionary for hints? 
        #print (dictionary_hints[])
        #input("do you wish to discontinue? type break to go to the next question")
        

        #remember to have a function that dont care about the spaces 
        #make another dictionary just for the words i want to test because it may be too hard 
