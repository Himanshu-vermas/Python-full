import random

target = random.randint(1, 100)

while True:
    userChoice = input("Guess the target or Quit : ")

    if userChoice == "Quit":
        break

    try:
        userChoice = int(userChoice)

        if userChoice == target:
            print("Success : Correct Guess!!")
            break
        elif userChoice < target:
            print("Your number was too small. Take a bigger guess..")
        else:
            print("Your number was too big. Take a smaller guess..")

    except ValueError:
        print("Please enter a valid number or Quit.")

print("-------------------GAME OVER-------------")