print("Welcome to my computer Quiz")

playing = input("Do you want to play?(yes/no) ")

if playing.lower() != "yes":
    quit()
print("Okay! let's play 🎊😎")
score = 0


answer = input("What is a CPU?: ")
if answer.lower() == "central processing unit":
    print('Correct!')
    score +=1
   
else:
    print("Incorrect!")

answer = input("What does GPU stand for?: ")
if answer.lower() == "graphic processing unit":
    print('Correct!')
    score +=1
   
else:
    print("Incorrect!")

answer = input("What does RAM stand for?: ")
if answer.lower() == "random access memory":
    print('Correct!')
    score +=1
   
else:
    print("Incorrect!")

answer = input("What does PSU?: ")
if answer.lower() == "power supply unit":
    print('Correct!')
    score +=1

else:
    print("Incorrect!")

print(f"you have got {(score/4) * 100}%! Congratulation🎉")