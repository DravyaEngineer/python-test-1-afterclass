secret = 27
max_attempts = 5
count =0
guess=0
print("="*42)
print(" NUMBER GUESSING GAME ")
print("="*42)
print("I have a secret number between 1 and 50.")
print("You have 5 attempts to guess it.")
print("After each wrong guess I will give you a hint.")
print()

while count < max_attempts and guess != secret:
    guess=int(input("Your guess: "))
    count= count+1
    if guess == secret:
        print("You have won!, Youre guess is correct. ")
    else:
        diff=guess - secret
        if diff>=20:
            print("Ice cold! - You are very far away from the answer.")
        elif diff>=10:
            print("Cold! - Still quite a distance to go.")
        elif diff >= 5 :
            print("Warm! - Almost There! ")
        else:
            print("Hot! - You are close to the answer! ") 
        remaining = count - max_attempts 
        if remaining > 0:
            for i in range(rows):
                for j in range(i+1):
                    print(remaining, end="")
                    remaining=remaining+1
                    print("Lives: ","*" * remaining)
                print()    

print("------- GAME OVER -------")
if guess != secret:
    print("Game Over, You have lost")                
    print("The secret number was: ",secret)