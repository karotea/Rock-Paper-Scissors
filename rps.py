import random

rps = {1: 'rock', 2: 'paper', 3: 'scissors'}

def checkValid(x):
    isValid = True
    if x != 'rock' and x != 'paper' and x != 'scissors':
        isValid = False
        while isValid == False:
            x = input("Choose a valid choice; rock, paper, scissors: ")
            if x == 'rock' or x == 'paper' or x == 'scissors':
                isValid = True
    return x
        

def checkWin(p1, p2):
    if p1 == 'rock' and p2 == 'scissors':
        return "I win!"
    elif p1 == 'rock' and p2 == 'paper':
        return "You win!"
    elif p1 == 'rock' and p2 == 'rock':
        return "It's a tie!"
    elif p1 == 'paper' and p2 == 'rock':
        return "I win!"
    elif p1 == 'paper' and p2 == 'paper':
        return "It's a tie!"
    elif p1 == 'paper' and p2 == 'scissors':
        return "You win!"
    elif p1 == 'scissors' and p2 == 'rock':
        return "You win!"
    elif p1 == 'scissors' and p2 == 'paper':
        return "I win!"
    elif p1 == 'scissors' and p2 == 'scissors':
        return "It's a tie!"


def main():
    print("Let's play Rock, Paper, Scissors!")
    num = random.randint(1, 3)
    p1 = rps[num]
    print("I picked my choice, now you.")

    p2 = input("Pick: rock, paper, or scissors\n")
    p2 = checkValid(p2)

    print(f"{p1} vs. {p2}...")
    msg = checkWin(p1, p2)
    print(msg)


if __name__ == '__main__':
    main()