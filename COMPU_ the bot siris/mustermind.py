# mustermind
import random
def genaret():
    ll=()
    while len(ll)<4:
        r=random.randint(0,9)
        if r not in ll:
            ll+=(r,)
    return ll
def cheek(ll,userlist):
    bull=cow=0
    for i in range(4):
        if userlist[i] in ll:
           if userlist[i] == ll[i]:
                bull+=1
           else:
                cow+=1
    return bull,cow
def main():
    def desision(bull,cow):
        if bull==4:
            print("You won")
            
        else:
            print(f"BULL= {bull}, COW={cow}")
        
    life=10
    
    ll=genaret()
    while True:
        while life>0  :
            print("WELCOME TO MUSTERMIND")
            userlist=list(eval(input("Enter number (make difarent each digit by,1234 means 1,2,3,4)")))
            life-=1
            bull,cow=cheek(ll,userlist)
            desision(bull,cow)
            if bull==4:
                 break
        if life<1:
            break
                
            
        
main()
            
            
            
    
