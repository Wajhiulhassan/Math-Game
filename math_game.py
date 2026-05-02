import tkinter as tk
import random

class MathGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Multiplication & Division Fun")
        self.score = 0
        self.current_question = None
        self.correct_answer = None
        
        # Question label
        self.question_label = tk.Label(root, text="", font=("Arial", 18))
        self.question_label.pack(pady=20)
        
        # Entry for answer
        self.answer_entry = tk.Entry(root, font=("Arial", 14))
        self.answer_entry.pack(pady=5)
        
        # Submit button
        self.submit_btn = tk.Button(root, text="Submit", command=self.check_answer, bg="yellow")
        self.submit_btn.pack(pady=5)
        
        # Feedback label
        self.feedback_label = tk.Label(root, text="", font=("Arial", 12))
        self.feedback_label.pack(pady=10)
        
        # Score label
        self.score_label = tk.Label(root, text="Score: 0", font=("Arial", 12))
        self.score_label.pack(pady=5)
        
        # Next question button
        self.next_btn = tk.Button(root, text="Next Question", command=self.new_question, state="disabled", bg="lightgreen")
        self.next_btn.pack(pady=5)
        
        self.new_question()  # start first question
    
    def new_question(self):
        # Generate a random multiplication or division question
        op_type = random.choice(["mul", "div"])
        if op_type == "mul":
            a = random.randint(2, 12)
            b = random.randint(2, 12)
            self.correct_answer = a * b
            self.question_label.config(text=f"{a} × {b} = ?")
        else:
            # Division: ensure integer result
            b = random.randint(2, 12)
            self.correct_answer = random.randint(2, 12)
            a = self.correct_answer * b
            self.question_label.config(text=f"{a} ÷ {b} = ?")
        
        self.answer_entry.delete(0, tk.END)
        self.answer_entry.config(state="normal")
        self.submit_btn.config(state="normal")
        self.next_btn.config(state="disabled")
        self.feedback_label.config(text="")
    
    def check_answer(self):
        try:
            user_ans = int(self.answer_entry.get())
        except:
            self.feedback_label.config(text="Please enter a number!", fg="orange")
            return
        
        if user_ans == self.correct_answer:
            self.score += 1
            self.feedback_label.config(text="🎉 Correct! Well done!", fg="green")
        else:
            self.feedback_label.config(text=f"❌ Wrong! The correct answer is {self.correct_answer}.", fg="red")
        
        self.score_label.config(text=f"Score: {self.score}")
        self.answer_entry.config(state="disabled")
        self.submit_btn.config(state="disabled")
        self.next_btn.config(state="normal")
    
# Run the game
root = tk.Tk()
game = MathGame(root)
root.mainloop()