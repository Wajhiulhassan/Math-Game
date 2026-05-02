import random

def ask_question():
    operation = random.choice(["*", "/"])
    if operation == "*":
        a = random.randint(2, 10)
        b = random.randint(2, 10)
        answer = a * b
        user_answer = int(input(f"What is {a} × {b}? "))
    else:
        # Division: ensure integer result
        b = random.randint(2, 10)
        answer = random.randint(2, 10)
        a = answer * b  # a is dividend, b divisor
        user_answer = int(input(f"What is {a} ÷ {b}? "))
    return user_answer == answer

score = 0
for _ in range(5):
    if ask_question():
        print("✅ Correct!")
        score += 1
    else:
        print("❌ Wrong!")
print(f"Game over! You got {score} out of 5 correct.")