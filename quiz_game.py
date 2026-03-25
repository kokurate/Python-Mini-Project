print("Welcome to my computer quiz!")


playing = input("Do you want to play? ")

# if playing != "yes":
#     quit()

# if playing.lower() != "yes":
if playing.upper() != "YES":
    quit()

print("Okay! Let's Play :) ")
score = 0


answer = input("What does CPU stand for? ")

if answer.lower() == "central processing unit":
    print("Correct")
    # score = score + 1
    score +=1

else:
    print("Incorrect!")



answer = input("What does GPU stand for? ")

if answer.lower() == "graphic processing unit":
    print("Correct")
    score +=1

else:
    print("Incorrect!")


answer = input("What does CTF stand for? ")

if answer.lower() == "capture the flag":
    print("Correct")
    score +=1

else:
    print("Incorrect!")


print("You got " + str(score) + " questions correct!") 

print("You got " + str((score/4) * 100) + "%") 