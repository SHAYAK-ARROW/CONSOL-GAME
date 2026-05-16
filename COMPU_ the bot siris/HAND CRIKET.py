import random
user_score = 0
compu_score = 0
user_player = 2
com_player = 2
ball=0
def tos():# make toss before game
    def game():#playing toss
        nonlocal options 
        while True:
            print("Choise H/T")
            user_Tos_choise=input().upper()#ekhane user er theke head tell nichre 
            if user_Tos_choise=="H":# ekhane kar ki role decide hocxhe 
                compu_Tos_choise="T"
                break
            if user_Tos_choise=="T":
                compu_Tos_choise="H"
                break
            else:
                print("wrong choise")
        r=random.randint(0,1)
        if options[r]== user_Tos_choise:
            return 0
        else:
            
            return 1
            
    def game_role():#chose bat or boll ar per toss
         t=game()
         a=("bat","ball")#bat boll er options 
         if t==1:#computer jite gele
             r=random.randint(0,1)
             print(f"Computer won the toss and chose to {a[r]}!")
             return a[r]#compu er role return korche
         else:#user jite gele 
             c=input("Enter your role (Bat/Ball)").lower()
             if c=="bat":
                 return a[1]#compu er role return korche
             else:
                 return a[0]#compu er role return korche
             
    options=("H","T")#head tell options
    print("READY to toss ?(y/n)")
    ch=input()
    if ch=="y":
         return game_role()
    else:
        exit()

def m_game(com):
    global user_score ,user_player,compu_score,com_player
    while True:
        try:
            user=int(input("Enter an number (1-6): "))
            if user>6 or user<1:
                raise ValueError
            else:
                break
        except ValueError:
            print("Please enter a vaild input")
    compu=random.randint(1,6)
    print(f"Compu={compu}")
    if com=="bat":
        if compu==user:
            print(f"OUT! Player {3 - com_player} is gone")
            com_player-=1
        else:
            print(f"compu score {compu}")
            compu_score+=compu
            
    if com=="ball":
        if compu==user:
            print(f"OUT! Player {3 - user_player} is gone")
            user_player-=1
        else:
            print(f"compu score {compu}")
            user_score+=user    
        

def main_game ():
    over=int(input("Input number of overs: "))
    global ball  ,com_player ,user_player, user_score, compu_score
    ball=over*6
    compu=tos()
    if compu=="bat":
        while com_player>0 and ball>0:
            m_game("bat")
            ball -= 1
        print("User : Bat")
        
        ball=over*6
        t=compu_score+1
        print(f"Terget: {t}")
        while user_player>0 and ball>0 and user_score<t:
            m_game("ball")
            ball -= 1

    elif compu=="ball":
        while user_player>0 and ball>0:
            m_game("ball")
            ball-=1
        print("User : ball")
        
        ball=over*6
        t=user_score+1
        print(f"Terget: {t}")
        while com_player>0 and ball>0 and compu_score<t:
            m_game("bat")
            ball-=1

    print(f"\nFinal Score -> You: {user_score} | Compu: {compu_score}")
    
    if user_score > compu_score:
        print("CONGRATULATIONS! YOU WON! 🏆")
    elif compu_score > user_score:
        print("COMPUTER WON! BETTER LUCK NEXT TIME. 🤖")
    else:
        print("IT'S A TIE! 🤝")
main_game()  

