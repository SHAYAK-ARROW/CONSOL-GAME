#By SHAYAK
#COMPU:bot seris 
import random as r
com_score=0
user_score=0
option=["R","P","S"]
print('''
  !! WELCOME !!
       TO
STONE PAPER SEASER


Do you want to play ? (y/n)
''')
ch=input().lower()
if ch=="y":
    print('''
Enter
R FOR STONE/ROCK
P FOR PAPER
S FOR SCISSORS
''')
    pass
else:
     exit()
while com_score<5 and user_score<5:
    choise=r.randint(0,2)
    com_ch=option[choise]
    while True:
        user_ch=input("ENTER YOUR CHOISE ").upper()
        if user_ch not in option:
            print("Wrong choise")
        else :
            break
    print(f"COMPUTER CHOISED {com_ch}")
    if com_ch==user_ch:
        print("TAI ! CHOISE ARE SAME")
    else:
        if (user_ch == "R" and com_ch == "S") or(user_ch == "P" and com_ch == "R")or (user_ch == "S" and com_ch == "P"):
            if user_score<0:
                user_score=0
            user_score+=1
        elif (user_ch == "S" and com_ch == "R")  or (user_ch == "R" and com_ch == "P")or(user_ch == "P" and com_ch == "S"):
            if com_score<0:
                com_score=0
            com_score+=1
        print(f"Score -> YOU: {user_score} | COMPUTER: {com_score}")
if com_score==5:
    print("COMPUTER WIN")
else:
    print("USER WIN")
