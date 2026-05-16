#By SHAYAK
#COMPU:the bot sirirs
#TYPEING TESTER 

import time , random
def reaction():
    print("REACTION TIME TEST")
    print("ENTER NUMBER OF LATTER TO TEST")
    while True:
        try:
            count=int(input())
            break
        except:
            print("INVAILD INPUT")
    print("STARTING GAME ")
    
    score=[]
    char=[]
    while count>0:
        r=chr(random.randint(35,126))
        char.append(r)
        print(f"' {r} '")
        start = time.time()  
        while True:
            user_input = input("Type correctly: ") 
    
            if user_input == r:
                end = time.time()
                
                score.append(end-start)
                break
            else:
                print("Wrong! Try again.")
        count-=1
    avg=sum(score)/len(score)
    print(f"AVARAGE TIME :{avg}   ")
def cheek(i):
            if score[i]<=1:
                y="GOOD"
                return y
            elif 1<score[i]<=1.8:
                y="NORMAL"
                return y
            elif score[i]>1.8:
                y="BAD"
                return y   
    for i in range(len(score)):
        
        x=cheek(i)
        print(f" {char[i]} ---- {score[i]}---------{x}")




reaction()
        
         
        
        
        #A Product of SHAYAK_ARROW

