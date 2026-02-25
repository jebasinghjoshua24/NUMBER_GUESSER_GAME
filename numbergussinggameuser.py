import random
def Random(a, b):
    return random.randint(a, b)

def CheckAns(ans, guess):
    if(ans > guess):
        print("Too Low")
        return
    elif(ans < guess):
        print("Too High")
        return
    else:
        print("You guessed correcctly")
        return
        
        
while True:
    print("---------WELCOME TO NUMBER GUESSER----------")
    print("1. Normal(1 - 10)")
    print("2. Medium(1 -100)")
    print("3. Hard(1 - 1000)")
    choice = int(input("Enter your choice:"))
    attempts = 1
    match(choice):
        case 1:
            while True:
                ans = Random(1, 10)
                print("I have chosen a number from 1 - 10")
                while True:
                    guess = int(input("Enter your guess:"))
                    attempts += 1
                    CheckAns(ans, guess)
                    if(ans == guess):
                        print("Attempts", attempts)
                        break
                break
        case 2:
            while True:
                ans = Random(1, 100)
                print("I have chosen a number from 1 - 100")
                while True:
                    guess = int(input("Enter your guess:"))
                    attempts += 1
                    CheckAns(ans, guess)
                    if(ans == guess):
                        print("Attempts", attempts)
                        break
                break
        case 3:
            while True:
                ans = Random(1, 1000)
                print("I have chosen a number from 1 - 1000")
                while True:
                    guess = int(input("Enter your guess:"))
                    attempts += 1
                    CheckAns(ans, guess)
                    if(ans == guess):
                        print("Attempts", attempts)
                        break
                break
        case _:
            print("Invalid option taking you to Hard mode")
            while True:
                ans = Random(1, 1001)
                while True:
                    guess = int(input("Enter your guess:"))
                    attempts += 1
                    CheckAns(ans, guess)
                    if(ans == guess):
                        print("Attempts", attempts)
                        break
                break
    gamecontinue = input("Do you want to play again(y/n):")
    if(gamecontinue[0] == "n"):
        break