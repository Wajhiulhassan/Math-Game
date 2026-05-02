# Math Game Python (Version 1)

A simple Python console math quiz game that asks the player 5 random multiplication or division questions and tracks the score.

## What it does

- Chooses either multiplication or division for each question.
- For multiplication, it asks a question with two numbers between 2 and 10.
- For division, it generates a clean integer result so the player can answer without fractions.
- Repeats 5 questions, shows whether each answer is correct, and prints the final score.

## File

- `math_game.py` — contains the interactive math quiz game.

## How to run

1. Make sure Python is installed.
2. Open PowerShell or Command Prompt in the project folder.
3. Run:

```powershell
python math_game.py
```

4. Enter integer answers when prompted.

## Example play

The game may ask:

```text
What is 6 × 7? 42
What is 30 ÷ 5? 6
```

## Learning goals

- Practice basic multiplication and division.
- Learn how a simple game loop works in Python.
- See how user input and conditional logic create interactive behavior.

## Notes

- The game uses random questions each time.
- The score is reported at the end, e.g. `Game over! You got 4 out of 5 correct.`
