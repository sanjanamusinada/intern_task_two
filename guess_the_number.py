import random
s_number = random.randint(1,100)
attempts=0
print("Guess the number between 1 and 100")
while True:
    guess = int(input("Enter: "))
    attempts += 1
    if guess > s_number:
        print("Too High")
    elif guess < s_number:
        print("Too Low")
    else:
        print("Guessed the correct number")
        print("No of attempts: ", attempts)
        break    