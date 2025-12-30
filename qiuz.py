import tkinter as tk
from tkinter import messagebox
import random

questions = [
    {
        "question": "What is the correct file extension for Python files?",
        "options": [".py", ".python", ".pt", ".pyt"],
        "answer": ".py"
    },
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["function", "def", "fun", "define"],
        "answer": "def"
    },
    {
        "question": "What will be the output of: print(2 ** 3)?",
        "options": ["6", "8", "9", "Error"],
        "answer": "8"
    },
    {
        "question": "Which data type is used to store multiple values in Python?",
        "options": ["int", "float", "list", "char"],
        "answer": "list"
    },
    {
        "question": "Which function is used to take input from user in Python?",
        "options": ["input()", "scan()", "read()", "get()"],
        "answer": "input()"
    }
]

random.shuffle(questions)

index = 0
score = 0

root = tk.Tk()
root.title("Python Quiz App")
root.geometry("500x420")
root.resizable(False, False)

question_label = tk.Label(
    root,
    text="",
    font=("Arial", 14),
    wraplength=450,
    justify="center"
)
question_label.pack(pady=20)

buttons = []

def load_question():
    question_label.config(text=f"Q{index+1}. {questions[index]['question']}")

    options = questions[index]["options"].copy()
    random.shuffle(options)   

    for i in range(4):
        buttons[i].config(
            text=options[i],
            command=lambda opt=options[i]: check_answer(opt)
        )

def check_answer(selected):
    global score, index

    if selected == questions[index]["answer"]:
        score += 1

    index += 1

    if index < len(questions):
        load_question()
    else:
        messagebox.showinfo(
            "Quiz Finished",
            f"Your Score: {score} / {len(questions)}"
        )
        root.destroy()

for i in range(4):
    btn = tk.Button(
        root,
        text="",
        font=("Arial", 12),
        width=30,
        height=2
    )
    btn.pack(pady=5)
    buttons.append(btn)

load_question()

root.mainloop()
