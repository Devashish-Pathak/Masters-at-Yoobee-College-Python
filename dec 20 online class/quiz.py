#assignment


import json
from pathlib import Path


# Section A: Represent the player
class Player:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.score = 0


# Section B: Represent and check a question
class Question:
    def __init__(self, prompt, answer):
        self.prompt = prompt
        self.answer = answer

    def check_answer(self, reply):
        return reply.strip().lower() == self.answer.strip().lower()


# Section C: Load questions from a file
def load_questions():
    file_path = Path(__file__).with_name("questions.json")

    with open(file_path, "r") as file:
        data = json.load(file)

    questions = []

    for item in data:
        question = Question(item["prompt"], item["answer"])
        questions.append(question)

    return questions


# Section D: Run the quiz and display the score
def play(player, questions):
    player.score = 0

    print("\nLet's begin the quiz!")

    for question in questions:
        print("\n" + question.prompt)
        reply = input("Your answer: ")

        if question.check_answer(reply):
            print("Correct!")
            player.score += 1
        else:
            print("Incorrect!")
            print("Correct answer:", question.answer)

    print(f"\n{player.name}, you scored "
          f"{player.score} out of {len(questions)}.")


# Main program
def main():
    print("Welcome to the General Knowledge Quiz!")

    name = input("Enter your name: ")
    age = int(input("Enter your age: "))

    player = Player(name, age)
    questions = load_questions()

    # Section E: Allow the same player to play again
    while True:
        play(player, questions)

        again = input("\nWould you like to play again? (yes/no): ")

        if again.strip().lower() != "yes":
            print("Thank you for playing!")
            break


if __name__ == "__main__":
    main()
