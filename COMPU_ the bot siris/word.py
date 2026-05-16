#By SHAYAK
#By shayak
## this is a word guessing game . this is made of normal string and list methods 
import random as r

# database:para storage 
para = [
    "The cat sat on the mat. Dogs love to run in the park.",  
    "Python is a great language. Coding makes life very easy.",  
    "I have a cat and I use Instagram to post my story.",  
    "Space exploration is very strong. I study the stars at night."  
]
prize=[50,90,140,200]#prize jog biyiog korte hobe tai rakha 

t = 0#total try
ch =0 #user er level define
ch1=0 #USER ER  input nite
t1=0#kota true seta track korte use hobe
c1=1 # koto bar llife extra pabe seta hisab kobe 
count=0 #actualy koto bar khelche user
flag=0# jate ekta possition e user er input letter na thakle bar bar wrong input na bolote hoy

#reserved for futere use 
while True:
    # show menu to user 
    print('''
-------WELCOME-------

    GUESSING GAME

_________MENU________

LAVEL 1:(❤-  LETTER + 2) (PRIZE- 50 CHOCOLET)
LAVEL 2:(❤-  LETTER + 4) (PRIZE- 90 CHOCOLET)
LAVEL 3:(❤-  LETTER + 5) (PRIZE- 140 CHOCOLET) [IF UNSUFFICIENT LIFE EXTRA ❤ 2  BUT PRIZE -15]
LEVEL 4:(❤-  LETTER + 6) (PRIZE- 200 CHOCOLET) [IF UNSUFFICIENT LIFE EXTRA  2 ❤ BUT PRIZE -30(TWO TIME)]

[GET 1 TRY IF CORRESPONDING 3 TRY IS TRUE]''')

    # take level from user 
    try:
        ch = int(input("Select Level: "))
        if ch > 4 or ch < 1:
            ch = int("ch") # Force ValueError
    except ValueError:
        print("Enter a valid lavel")
        continue  

    #user ke paragraph ta dekhiye deoya holo
    print(f"Plese read care fully the parragraph to solve this game \n {para[ch-1]}")
   #somosto : ;'"., replace kora holo
    para[ch-1] = para[ch-1].strip(".")
    para[ch-1] = para[ch-1].strip(":")
    para[ch-1] = para[ch-1].strip(";")
    para[ch-1] = para[ch-1].strip("'")
    para[ch-1] = para[ch-1].strip('"')
    
    ll = para[ch-1].split()#space er basis e para ke word list e convert kora holo
    
    word = ll[r.randint(0, len(ll)-1)]#random word guess korchi para theke 

    word2=["_"]*len(word)#user ke dekhanor duplicate list banachi 

    #try kota deoya hobe scecial
    if ch==1:
        t=len(word)+2
    elif ch==2:
        t=len(word)+4
    elif ch==3:
        t=len(word)+5
        c1=1
    elif ch==4:
        t=len(word)+6
        c1=2
    
    w1=list(word.lower())   
    #main engine
    while t>0 and w1!=word2:
        print(word2)
        print("Enter your choised latter")
        ch1=input().lower()
        t-=1 # input neoya holo songe songe try komano holo
        flag=0

        for i in range  (len(word)):
             if ch1==w1[i]:
                 word2[i]=ch1 # user er guess cheek kore jodi thik hoy dash er jay gay  bosanao holo
                 flag=1
                 
             
        if flag==1:
            print("GUESS CORRECT")
            print(word2)
            t1+=1
        else:
            print("Wrong Guess letter not in word")
            t1=0

        if t1==3:#por por tinbar thik utoor dile ekta reward life pache 
                 t+=1
                 t1=0
             # 3 and 4 lavel er jono special life
             
        if (ch==3 or ch==4)and t==0 and c1>0:
                 t+=1
                 c1-=1
                 if ch==3:
                     prize[ch-1]-=15#level 3 er jonno 
                 elif ch==4:
                     prize[ch-1]-=30#level 4 er jonno
        count+=1
        print("Life" +"❤"*t)


    if w1==word2:
            print(f" YOU WON . USED TRY {count} \n WORD IS{word} YOUR PRIZE={prize[ch-1]}")
    else:
            print(f"YOU LOST WORD IS{word}")
                
                 
                      ##### A  SHAYAK_ARROW PRODUCT