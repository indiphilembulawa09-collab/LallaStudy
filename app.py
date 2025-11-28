import tkinter as tk
from tkinter import simpledialog, messagebox, ttk
import json
import os
import random

QUESTION_FILE = "questions.json"
subjects = ["Math","Science","History","Geography","English","Life Orientation","Computer Science","Economics","Physical Education","Art"]

if os.path.exists(QUESTION_FILE):
    with open(QUESTION_FILE, "r") as f:
        questions = json.load(f)
else:
    questions = []

class StudyApp:
    def __init__(self, master):
        self.master = master
        self.master.title("High School Study App")
        self.index = 0
        self.score = 0
        self.current_quiz = []

        self.subject_var = tk.StringVar()
        self.subject_menu = ttk.Combobox(master, values=subjects, textvariable=self.subject_var)
        self.subject_menu.set("Select Subject")
        self.subject_menu.pack(pady=5)

        self.start_quiz_btn = tk.Button(master, text="Start Quiz", command=self.start_quiz)
        self.start_quiz_btn.pack(pady=5)

        self.question_label = tk.Label(master, text="", font=("Arial", 16), wraplength=400)
        self.question_label.pack(pady=20)

        self.var = tk.StringVar()
        self.options_buttons = []
        for i in range(4):
            btn = tk.Radiobutton(master, text="", variable=self.var, value="", font=("Arial", 14))
            btn.pack(anchor="w", padx=50, pady=5)
            self.options_buttons.append(btn)

        self.check_btn = tk.Button(master, text="Submit Answer", command=self.check_answer)
        self.check_btn.pack(pady=10)

        self.next_btn = tk.Button(master, text="Next Question", command=self.next_question)
        self.next_btn.pack(pady=10)

        self.add_question_btn = tk.Button(master, text="Add New Question", command=self.add_question)
        self.add_question_btn.pack(pady=10)

        self.reset_quiz()

    def reset_quiz(self):
        self.index = 0
        self.score = 0
        self.current_quiz = []
        self.question_label.config(text="Select a subject and click 'Start Quiz' to begin.")
        self.var.set(None)
        for btn in self.options_buttons:
            btn.config(text="", value="")

    def start_quiz(self):
        subject = self.subject_var.get()
        if subject not in subjects:
            messagebox.showwarning("Warning", "Please select a valid subject.")
            return
        self.current_quiz = [q for q in questions if q["subject"] == subject]
        if not self.current_quiz:
            messagebox.showinfo("No Questions", f"No questions available for {subject}.")
            return
        random.shuffle(self.current_quiz)
        self.index = 0
        self.score = 0
        self.load_question()

    def load_question(self):
        q = self.current_quiz[self.index]
        self.question_label.config(text=q["question"])
        self.var.set(None)
        options = q["options"].copy()
        random.shuffle(options)
        for i, option in enumerate(options):
            self.options_buttons[i].config(text=option, value=option)

    def check_answer(self):
        if not self.current_quiz:
            return
        selected = self.var.get()
        if not selected:
            messagebox.showwarning("Warning", "Please select an answer!")
            return
        correct = self.current_quiz[self.index]["answer"]
        if selected == correct:
            self.score += 1
            messagebox.showinfo("Result", "Correct!")
        else:
            messagebox.showinfo("Result", f"Incorrect! The correct answer was: {correct}")

    def next_question(self):
        if not self.current_quiz:
            return
        self.index += 1
        if self.index >= len(self.current_quiz):
            messagebox.showinfo("Finished", f"You completed the quiz!\nYour score: {self.score}/{len(self.current_quiz)}")
            self.reset_quiz()
        else:
            self.load_question()

    def add_question(self):
        subject = simpledialog.askstring("Input", f"Enter subject ({', '.join(subjects)}):", parent=self.master)
        if subject not in subjects:
            messagebox.showwarning("Warning", "Please enter a valid subject from the list!")
            return
        question_text = simpledialog.askstring("Input", "Enter the question:", parent=self.master)
        options = []
        for i in range(4):
            opt = simpledialog.askstring("Input", f"Enter option {i+1}:", parent=self.master)
            options.append(opt)
        answer = simpledialog.askstring("Input", "Enter the correct answer exactly as typed above:", parent=self.master)
        questions.append({"subject": subject,"question": question_text,"options": options,"answer": answer})
        with open(QUESTION_FILE, "w") as f:
            json.dump(questions, f, indent=4)
        messagebox.showinfo("Success", "Question added and saved successfully!")

if __name__ == "__main__":
    root = tk.Tk()
    app = StudyApp(root)
    root.mainloop()
