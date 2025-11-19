import random
def guess(x):
    random_number=random.randint(1,x)
    guess=0
    while guess!=random_number:
        guess=int(input("Guess the number between 1 and {}: ".format(x)))
        print()
        if guess<random_number:
            print("Heyy Too low,Please Guess again!!")
        elif guess>random_number:
            print("Its too High,Guess again!")
    print("Yayy!! You Guessed Correct! Its {}".format(x))

def compguess(x):
    low=1
    high=x
    feedbackvar=''
    while feedbackvar!='c' and low!=high:
        guess=random.randint(low,high)
        feedbackvar=input("Is {} too High (H) or low (L) or Correct (C)".format(guess)).lower()
        if feedbackvar=='h':
            high=guess-1
        elif feedbackvar=='l':
            low=guess+1
    print("Yayy The computer guessed your number correctly!! its {}".format(guess))




# guess(10)
compguess(10)