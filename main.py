#author: Luiz Eduardo Santos Silva
#integraiton project final
#videos used as base for the features in the project: #https://www.youtube.com/watch?v=daefaLgNkw0 (dictionary, list)
#https://www.youtube.com/watch?v=9Os0o3wzS_I&utm_ (functions)
#https://www.youtube.com/watch?v=JJ5Cq6I9lbs&utm_ (strings and input validation)


#base variables for the following defined functions
MAX_ATTEMPTS = 3
VALID_REPLAY_RESPONSES = ("yes", "no")
OPTION_LETTERS = "abcdefghijklmnopqrstuvwxyz"

#dictionary for questions and the options
#https://www.youtube.com/watch?v=daefaLgNkw0 where I saw how to properly do it
QUESTIONS = [
    {
        "prompt": (
            "Question 1 (Easy): What is the name of the "
            "protagonist?"
        ),
        "options": [
            "Shinji Ikari",
            "Misato Katsuragi",
            "Gendo Ikari",
            "Asuka Soryu",
        ],
        "correct": "a",
        "difficulty": "Easy",
        "points": 1,
    },
    {
        "prompt": (
            "Question 2 (Easy): What is the name of the "
            "Evangelion that appears in the first episode?"
        ),
        "options": [
            "RX-78-2",
            "Eva Unit 13",
            "Jet Alone",
            "Eva Unit 01",
        ],
        "correct": "d",
        "difficulty": "Easy",
        "points": 1,
    },
    {
        "prompt": (
            "Question 3 (Easy): Did Shinji initially want "
            "to pilot the Eva?"
        ),
        "options": [
            "Yes",
            "No",
        ],
        "correct": "b",
        "difficulty": "Easy",
        "points": 1,
    },
    {
        "prompt": (
            "Question 4 (Medium): What are the Evas really?"
        ),
        "options": [
            "Giant robots",
            "Aliens",
            "Clones from Adam and Lilith",
            "Artificial intelligence",
        ],
        "correct": "c",
        "difficulty": "Medium",
        "points": 3,
    },
    {
        "prompt": (
            "Question 5 (Hard): What was Gendo Ikari's "
            "real plan in the end?"
        ),
        "options": [
            (
                "Use the Human Instrumentality Project "
                "to reunite with his wife"
            ),
            "Use Human Instrumentality to control the world",
            "Use Human Instrumentality to destroy the world",
            (
                "Use the power of the Impact to rebuild "
                "the world in his image"
            ),
        ],
        "correct": "a",
        "difficulty": "Hard",
        "points": 5,
    },
]

#new function for the questions
def ask_question(question, question_number):
    print(question["prompt"])
    #used to count how many valid options are there for each question
    valid_answers = OPTION_LETTERS[:len(question["options"])]
    #this one adds the letters in the options and put them in uppercaps
    for letter, option in zip(valid_answers, question["options"]):
        print(f"{letter.upper()}. {option}")
    #this part serve to calculate the number of attempts until the use get the question right
    attempts_remaining = MAX_ATTEMPTS
    selected_answer = None
    was_correct = False

   #this keeps the loop running until the user get the question right
    while attempts_remaining > 0 and not was_correct:
        #this converts the letters from uppercase to lowercase so the code doesnt need
        #a long line of code with all the option in different format
        answer = input("Select an option: ").strip().lower()
        #this is to check wether or not the inputed answer is a valid or not answer
        if answer not in valid_answers:
            print(
                "Invalid option. Enter one of the letters "
                f"shown: {', '.join(valid_answers).upper()}."
            )
        else:   #this part is to check if the answer was correct or if the user lost an attempt
            selected_answer = answer

            if answer == question["correct"]:
                was_correct = True
                print("Correct! Well done.")
            else:
                attempts_remaining -= 1
                print("That answer is incorrect.")

                if attempts_remaining > 0:
                    print(
                        f"You have {attempts_remaining} "
                        "attempt(s) remaining."
                    )
#this part gives or not the users point
    if was_correct:
        points_earned = question["points"]
        print(f"You earned {points_earned} point(s).")
    else:
        points_earned = 0
        print(
            "You have used all your attempts. "
            f"The correct answer was "
            f"{question['correct'].upper()}."
        )

    return points_earned, was_correct, selected_answer

#new function to calculate score
def calculate_score(results):

    total_earned = 0
    total_possible = 0
    # this part calculates the amount of point that the user archived
    for result in results:
        total_earned += result["earned"]
        total_possible += result["possible"]
    # this is in case the user didnt score any points
    if total_possible == 0:
        return 0.0
    #% calculation
    return (total_earned / total_possible) * 100

#this is a new function made to display the results of the quiz
def display_results(results):

    total_earned = 0
    total_possible = 0
    correct_count = 0

    difficulty_scores = {
        "Easy": [0, 0],
        "Medium": [0, 0],
        "Hard": [0, 0],
    }

    print("QUIZ RESULTS")
    #this loop goes through the results dictionary and calculates the points made by the user
    for result in results:
        total_earned += result["earned"]
        total_possible += result["possible"]
        #this checks wheter the answer was correct
        if result["correct"]:
            correct_count += 1
            status = "Correct"
        else:
            status = "Incorrect"

        print(
            f"Question {result['number']}: {status} "
            f"({result['earned']}/{result['possible']} points)"
        )

        difficulty = result["difficulty"]
        difficulty_scores[difficulty][0] += result["earned"]
        difficulty_scores[difficulty][1] += result["possible"]

    final_score = calculate_score(results)

    print(f"Correct answers: {correct_count}/{len(results)}")
    print(f"Points earned: {total_earned}/{total_possible}")
    print(f"Final score: {final_score:.2f}%")

    print("SCORE BY DIFFICULTY")

    for difficulty, scores in difficulty_scores.items():
        earned, possible = scores
        print(f"{difficulty}: {earned}/{possible} points")

    if final_score == 100:
        print("perfect score")
    elif final_score >= 70:
        print("great job")
    elif final_score >= 40:
        print("good effort")
    else:
        print("go watch the series")


#funtion to display the results
def run_quiz():
#result list
    question_results = []

    #rule printing
    print("Welcome to the Neon Genesis Evangelion Quiz!")
    print("The quiz contains five multiple-choice questions.")
    print(
        "You have three attempts for each question. "
        "Invalid entries do not use an attempt."
    )
    print("Easy questions are worth 1 point.")
    print("Medium questions are worth 3 points.")
    print("Hard questions are worth 5 points.")

    for index, question in enumerate(QUESTIONS, start=1):
        earned, correct, selected = ask_question(question, index)

        #keeps the information needed for the final resutl
        result = {
            "number": index,
            "earned": earned,
            "possible": question["points"],
            "correct": correct,
            "selected": selected,
            "difficulty": question["difficulty"],
        }

        question_results.append(result)

    display_results(question_results)


#funtion to start the quiz
def main():
#this part decide if the quiz should run or not
    play = True
    while play:
        run_quiz()

    print("Thank you for playing. Goodbye!")



if __name__ == "__main__":
    main()
