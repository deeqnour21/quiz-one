# my name is deeq nour this hobby and python quetions
name = input("What is your name? ")
print(f"Welcome, {name}!")
score = 0

q1 = input("Q1: what is your father's name ")
if q1.lower() == "nour":
    print("Correct!")
    score += 1
else:
    print("Wrong!")

q2 = input("Q2: What keyword is used to define a function? ")
if q2.lower() == "def":
    print("Correct!")
    score += 1
else:
    print("Wrong!")


q3 = input("Q3: What symbol is used for comments in Python? ")
if q3 == "#":
    print("Correct!")
    score += 1


q3 = input("Q3: Which one is easy python or javascript? ")
if q3 == "python":
    print("Correct!")
    score += 1


q3 = input("Q3:how is this bootcam? ")
if q3 == "cool":
    print("Correct!")
    score += 1
else:
    print("Wrong!")

print(f"{name}, you scored {score} out of 3.")
