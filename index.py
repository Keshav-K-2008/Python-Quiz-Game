import csv

def load_questions(filename):
    questions = []
    with open(filename, 'r') as file:
        reader = csv.reader(file)
        for row in reader:
            if row and len(row) == 6:
                question = row[0]
                options = row[1:5]
                answer = row[5].upper()
                questions.append({
                    'question': question,
                    'options': options,
                    'answer': answer
                })
    return questions

def load_high_score(filename):
    with open(filename, 'r') as file:
        content = file.read().strip()
        if content:
            return int(content)
        else:
            return 0

def save_high_score(filename, score):
    with open(filename, 'w') as file:
        file.write(str(score))

def main():
    questions = load_questions('questions.csv')
    print(f"Loaded {len(questions)} questions")
    if not questions:
        return

    score = 0
    total_questions = len(questions)

    print("Welcome to the Quiz Game!")
    print("Answer each question by typing A, B, C, or D.\n")

    i = 1
    for q in questions:
        print(f"Question {i}: {q['question']}")
        j = 0
        for option in q['options']:
            print(f"{chr(65 + j)}. {option}")
            j += 1
        user_answer = input("Your answer: ").strip().upper()
        if user_answer == q['answer']:
            print("Correct!\n")
            score += 1
        else:
            print(f"Wrong! The correct answer is {q['answer']}: {q['options'][ord(q['answer']) - 65]}\n")
        i += 1

    print(f"Your score: {score}/{total_questions}")

    high_score = load_high_score('highscore.txt')
    if score > high_score:
        print("New high score!")
        save_high_score('highscore.txt', score)
        high_score = score
    else:
        print(f"High score: {high_score}")

if __name__ == "__main__":
    main()