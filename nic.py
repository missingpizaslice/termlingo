mcq_questions = [
    {
        "question": "If someone says that they are shag. How are they feeling?",
        "options": ["A. Happy", "B. Tired", "C. Annoyed", "D. None of the above"],
        "answer": "B"
    },
    {
        "question": "If someone calls you kiasu, what does that mean?",
        "options": ["A. Being generous", "B. Acting tough", "C. Afraid to lose or miss out", "D. Clueless"],
        "answer": "C"
    },
    {
        "question": "Which of the following is NOT typically a Singlish slang term?",
        "options": ["A. Sian", "B. Walao", "C. Bloke", "D. Lah"],
        "answer": "C"
    },
    {
        "question": "If someone says 'Paiseh' after accidentally bumping into you, what would be the most suitable response?",
        "options": ["A. Don't worry. It's okay.", "B. How dare you!", "C. Oh, sorry to hear that.", "D. Haha! That's hilarious!"],
        "answer": "A"
    },
    {
        "question": "Which Singlish term would you use if you are feeling super tired or uninterested in something?",
        "options": ["A. Bojio", "B. Alamak", "C. Steady", "D. Sian"],
        "answer": "D"
    },
    {
        "question": "If someone says 'Catch no ball' what does it mean?",
        "options": ["A. They are tired", "B. They do not understand what is going on", "C. They want to play a sport", "D. They forgot something"],
        "answer": "B"
    },
    {
        "question": "What does 'Kaypoh' mean in Singlish?",
        "options": ["A. Confused", "B. Nosy", "C. Hardworking", "D. Wealthy"],
        "answer": "B"
     },
    {
        "question": "What does 'Eye Power' mean in Singlish?",
        "options": ["A. Using your eyes to help someone", "B. Good at watching something closely", "C. Pretending to help but not actually doing anything", "D. Having sharp eyesight"],
        "answer": "C"
    },
    {
        "question": "What does 'Yaya papaya' mean in Singlish?",
        "options": ["A. A fruit", "B. A person who is quiet", "C. A person who is being silly", "D. A person who is arrogant or proud"],
        "answer": "D"
    },
    {
        "question": "What does 'Lor' mean in Singlish?",
        "options": ["A. To express sarcasm", "B. To show excitement", "C. To make a strong demand", "D. To express disappointment"],
        "answer": "A"
    },


]

def get_mcq_qn_length():
    return len(mcq_questions)

def run_mcq(questions):

    print("Welcome to the MCQ quiz!")
    print("You will be given a series of questions and you have to choose the correct answer from the options provided.")
    print("You can type 'skip' to move to the next question or 'exit' to quit the quiz.")
    print("-" * 40)

    quiz_questions = []
    score = 0
    
    # take the list of indexes and turn it into a list of questions in that order
    for question_no in questions:
        quiz_questions.append(mcq_questions[question_no])
        # print(quiz_questions)
        # print("\n")

    for i in range(len(quiz_questions)):
        print(f"Question {i + 1}: {quiz_questions[i]['question']}")
        for option in quiz_questions[i]['options']:
            print(option)
        # presents the corresponding question and options to the user
    
        answer = input("Your answer (A/B/C/D): ").strip().upper()

        valid_answers = ['A', 'B', 'C', 'D', 'SKIP', 'EXIT']
        while answer not in valid_answers:
            print("Invalid input. Please try again.")
            answer = input("Your answer (A/B/C/D): ").strip().upper()
            # capilatize the answer
    
        if answer == quiz_questions[i]['answer']:
            print("Correct!")
            print("-" * 40)
            score += 1
        elif answer == "EXIT":
            break
        elif answer == "SKIP":
            continue
        else:
            print(f"Wrong! The correct answer was {quiz_questions[i]['answer']}.")
            print("-" * 40)
        # prints whether qanswer is correct or wrong and updates the score
            
 
    print(f"\nYour final score is {score} out of {len(quiz_questions)}.")

# qns = [3,2,1,0,4]

# run_mcq(qns)