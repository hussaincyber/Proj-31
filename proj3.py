import random
class FruitQuiz:
    def __init__(self, data):
        self.data = data
        self.fruits = list(data.keys())
    def execute_quiz(self, n=3):
        if not self.data:
            print("Quiz data empty.")
            return
        print("Fruit Color Quiz")
        if n > len(self.fruits):
            q_list = random.choices(self.fruits, k=n)
        else:
            q_list = random.sample(self.fruits, k=n)
        score = 0
        for i, fruit in enumerate(q_list):
            correct = self.data[fruit].lower().strip()
            print(f"Question {i + 1} of {n}:")
            user_input = input(f"Color of {fruit}? ").lower().strip()
            if user_input == correct:
                print("Correct")
                score += 1
            else:
                print(f"Incorrect. It is {correct}.")
        print("Results")
        print(f"Score: {score}/{n}")
fruit_colours = {
    "Apple": "Red",
    "Banana": "Yellow",
    "Lime": "Green",
    "Orange": "Orange",
    "Grape": "Purple",
    "Strawberry": "Red",
    "Blueberry": "Blue"
}
game = FruitQuiz(fruit_colours)
game.execute_quiz(n=5)