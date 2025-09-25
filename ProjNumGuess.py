
list1=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]

print("A random number has been chosen from the list below. Guess which number it is")
print(list1)

guess=0
while guess!=13:
    guess=int(input("Enter your guess.  "))
    if 0<guess<20:
        if guess>13:
            print("Your guess is too high... Try Again!!!")
        else:
            print("Your guess is too low... Try Again!!!")
    else:
        print("Please Enter a number that is in the given list.")

print("Nice!!! You guessed correctly!")
