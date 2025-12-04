import random
n = random.randint(1,100)
a = -1
guesses = 0
while (a != n):
    a = int(input("Guess the number:"))
    if (a > n):
        print("LOWER THE NUMBER PLEASE")
        guesses += 1
    elif(a < n):
        print("HIGHER THE NUMBER PLEASE")    
        guesses += 1

print(F"You have gussed the number {n} correctly in {guesses} attempt")        
