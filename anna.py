import random

# need to fix input validation to accept certain special charaters like "?" or can just remove that one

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

def hangman_qn_bank_length():
    return len(singlish_words)

def hangman_game(qns):
    print("-" * 40)
    print("Welcome to the Hangman game!")
    print("Guess the Singlish word or phrase based on the given meaning.")
    print("You have at least 3 tries for each word. Type 'skip' to move to the next word or 'exit' to quit the game.")
    print("-" * 40 + "\n")

    true_points = 0
    words = {}
    for index in qns:
        # print("index:", index)
        question = list(singlish_words.values())[index]
        answer = list(singlish_words.keys())[index]
        words[answer] = question
        # print("question:", question)
        # print("answer:", answer)
    # random.shuffle(words)  # Shuffle words for random order

    

    for i in words:
        word = i.lower()
        meaning = words[i]
        guessed_letters = set()
        attempts = max(3, len(word) + 2)  # At least 3 tries
        display = ["_" if char != " " else " " for char in word]  # Show spaces
        
        print("Phrase meaning: {}".format(meaning))
        
        while attempts > 0:
            print("Word:", " ".join(display))
            guess = input("Enter your guess (Attempts left: {}): ".format(attempts)).strip().lower()

            if guess == "exit":
                print("Exiting the game. Thank you for playing!")
                print("-" * 40)
                return
            elif guess == "skip":
                print("The correct word/phrase was: {}. Moving to the next one.".format(word))
                print("-" * 40)
                break

            # Check if the guess is valid
            if len(guess) != 1 or not guess.isalpha():
                print("Invalid input. Please guess a single letter.")
                print("-" * 40)
                continue

            # Check if the letter was already guessed
            if guess in guessed_letters:
                print("You already guessed that letter!")
                print("-" * 40)
                continue

            guessed_letters.add(guess)
            attempts -= 1  # Reduce attempts 

            # Update the display if the guess is correct
            if guess in word:
                print("Correct guess!")
                print("-" * 40)
                for i in range(len(word)): 
                    if word[i] == guess:
                        display[i] = guess
            else:
                print("Incorrect guess.")
                print("-" * 40)

            # Check if the word is guessed completely
            if "_" not in display:
                print("Congratulations! You guessed the word/phrase: {}".format(word))
                print("-" * 40)
                true_points += 1
                break
        else:
            print("Out of attempts! The correct word/phrase was: {}".format(word))
            print("-" * 40)

    print("Your total score is {}/{}.".format(true_points, len(words)))
    print("-" * 40)
    return "Game Over"

# Example usage

# qns = random.sample(range(hangman_qn_bank_length()), 5)
# print("Questions:", qns)

# hangman_game(qns)
