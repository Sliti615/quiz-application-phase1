import tkinter as tk
import json

with open("quiz.json", "r") as file:
    data = json.load(file)


class Quiz:
    def __init__(self, root):
        self.root = root
        self.score = 0
        self.currentQuestion = 0
        self.totalQuestions = len(data)
        self.choice = tk.StringVar()

        self.questionLabel = tk.Label(root, text="", font=("Arial", 16), wraplength=500)
        self.questionLabel.pack(pady=20)

        self.options = []

        for i in range(4):
            option = tk.Radiobutton(
                root,
                text="",
                variable=self.choice,
                value="",
                font=("Arial", 12),
                anchor="w"
            )
            option.pack(fill="x", padx=40, pady=5)
            self.options.append(option)

        self.checkButton = tk.Button(root, text="Check Answer", command=self.checkAnswer)
        self.checkButton.pack(pady=20)

        self.displayQuestion()

    def displayQuestion(self):
        question = data[self.currentQuestion]

        self.questionLabel.config(text=question["question"])
        self.choice.set("")

        for i in range(4):
            self.options[i].config(
                text=question["options"][i],
                value=question["options"][i]
            )

    def checkAnswer(self):
        answer = self.choice.get()
        correct = data[self.currentQuestion]["answer"]

        if answer == correct:
            self.score += 1
            print("Correct!")
        else:
            print("Wrong!")

        if self.currentQuestion < self.totalQuestions - 1:
            self.currentQuestion += 1
            self.displayQuestion()
        else:
            self.questionLabel.config(
                text="Quiz finished! Score: "
                + str(self.score)
                + "/"
                + str(self.totalQuestions)
            )

            for option in self.options:
                option.pack_forget()

            self.checkButton.pack_forget()


root = tk.Tk()
root.title("Quiz Application")
root.geometry("600x450")

quiz = Quiz(root)

root.mainloop()
