def quiz_game():
    score = 0

    print("Welcome to the Quiz Game!")
    print("--------------------------")

    # Question 1
    print("1. What is the capital of India?")
    answer = input("a) Mumbai  b) Delhi  c) Kolkata\nEnter your answer: ")
    if answer.lower() == "b":
        print("Correct!\n")
        score += 1
    else:
        print("Wrong! Correct answer is Delhi\n")

    # Question 2
    print("2. Which language is used for web development?")
    answer = input("a) Python  b) HTML  c) C++\nEnter your answer: ")
    if answer.lower() == "b":
        print("Correct!\n")
        score += 1
    else:
        print("Wrong! Correct answer is HTML\n")

    # Question 3
    print("3. Who is known as the Father of Computers?")
    answer = input("a) Charles Babbage  b) Elon Musk  c) Bill Gates\nEnter your answer: ")
    if answer.lower() == "a":
        print("Correct!\n")
        score += 1
    else:
        print("Wrong! Correct answer is Charles Babbage\n")

    print("--------------------------")
    print("Your Score:", score, "/ 3")
