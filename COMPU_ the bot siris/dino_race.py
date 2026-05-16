#By SHAYAK
#SHAYAK_ARROW
#DINOGAME
import os,time,msvrt                                                      #---VARRIABLE DICLARETION START 
dino=["||",[[0][0]]]                                  #---MAIN DINI ER DEFINEETION
 
sky1 = [" "] * 100                                    #---CLUDE LAVEL
sky2 = [" "] * 100                                    #---JUMPER POSSSITION AND BIRD 
obj  = [" "] * 100                                    #---RUNNING PATH OF DINO AND CATUS LAEL
road = ["="] * 100                                    #--- ROAD FOR SHOW ONLY 
cactus=None                                           #---CACTUS BANANOR JONNO AND TRAC RAKHTE BIRD BANANO HOYECHE KINA 
bird=None                                             #---BIRD BANANOR JONO AND TRAC RAKHTE BIRD BABANO HOYECVHE KINA
obj_pos=None                                          #---OI POSSITION E ONNO KONO OBJECT ACHE KINA KARON UPOR NICHE DUI JAY GAYI I OBJ THAKLE KHELA JABE NA 
jump_trac=False                                       #---JUMP TRACE ER JONO
score=0
grid = [sky1, sky2,obj, road ]                        #---main struct banano holo

#varriables declaretion end

class Engine:                                         #---ENGINE CLASS BANIYE PHISICAL CALCULETION KORA HOCHE 
    def jump(self,i,j):                               #---JUMP ERLOGIC 
        global dino,grid,jump_trac
        if grid[i-1][j+1]==" ":                       #---COLLISION CHEK JE GHORE JETE CHACHI DINO SEI GHORE KI KIKHU ACHE KI NA CHEEKING 
            grid[i-1][j+1]=dino[0]
            grid[i][j]=""
            score+=1                                  #---SCORE BARANO HOCHE 
            jump_trac=True                            #---JUMP KORECHE KINA TRACE RAKHA HOCHE   
            return "ok"
        else:
            return "collition"
 
    def move(self,i,j):
        global dino,grid,jump_trac,score
        if jump_trac==False:                           #---JUMP TRACE THEKE CHEEK KORA HOCHE JUMP KORECHE KINA 
            if grid[i][j+1]==" ":                      #---COLLISION CHEK JE GHORE JETE CHACHI DINO SEI GHORE KI KIKHU ACHE KI NA CHEEKING 
                grid[i][j+1]=dino[0]
                grid[i][j]=" "
                score+=1                               #---SCORE BARANO HOCHE 
            else:
                return "collition"
        else:
            if grid[i][j+1] is None:                   #---COLLISION CHEK JE GHORE JETE CHACHI DINO SEI GHORE KI KIKHU ACHE KI NA CHEEKING 
                grid[i+1][j+1]=dino[0]
                grid[i][j]=" "
                score+=1                               #---SCORE BARANO HOCHE 
            else:
               return "collition"
          
    def obj_makeing(J):                                #---OBJECT BANANO ER JONNO
        global grid, cactus,bord,obj_pos
        if cactus is False:                            #---CACTUS ER JONNO
            r=randome.randint(8,18)                    #---OBEJECT ER POS GEBARET KORA HOCHE 
            while r==obj_pos:
                r=randome.randint(8,18)                #---EKI POS E JATE DUITO OBJECT NA SE SEI JONNO 
            grid[2][J+r]="c"               
            obj_pos=r
            cactus=J+r                                 #---CACTUS ER POS MONE RAKHA HOCHE JATE OI POS CROSS ER POR ABAR CACTUS BANANO JAY 
        if bird is False:
            r=randome.randint(8,18)
            while r==obj_pos:                          #---EKI POS E JATE DUITO OBJECT NA SE SEI JONNO
                r=randome.randint(8,18)
            grid[1][J+r]="b"
            obj_pos=r
            bird=J+r                                   #---BIRD ER POS MONE RAKHA HOCHE JATE OI POS CROSS ER POR ABAR BIRD BANANO JAY
   
            
    def obj_reset(i,j):
        global cactus, bird                            #---BIRD AND CATUS RESET HOCHE JATE EKBAR TOIRI ER POR ARO TOIRI HOTE PARE AND JENO NA THAME 
        if j>cactus:
            cactus=False
        if  j>bird:
            bird=False

    
        
        
def render(score):                                      #---SCREEN TORI KORAR JONNO
    global grid
    os.system('cls')                                    #---AGER LEKHA MOCHA HOCHE WINDOS ER JONNO ONLY APPLYCABLE
    print("\n DINO GAME BY SHAYAK_ARROW",end="")        #---DETAILES PRINT HOCHE
    print(" "*50,end="")                                #---SPACE DEOYA HOCHE 
    print(f"SCORE:{score}")                             #---LIVE SCORE DEKHANO HOCHE
    print("\n")
    for r in grid:
        print("",join=" ")                              #---JEHETU GAME TA EKTA LIST STRUCT E ACHE TO PRINT KORTE GELE ETA KINTU [ ] , NIYE PRINT HOBE TO EI BHABE ECH
                                                        #---ROW KE STRING BANIYE PRINT KORCHI JATE OI SOB NA ASE
            
        
 
def main():
    while True:
        
        i,j=2,5                                         #---DINO ER POS DEFINE KORE NICHI AGFEI 
        grid[i][j] = dino[0]                            #---DINO ER CHINHO SET KORA HOCHE
        if msvcrt.kbhit():                              #---EI BISESH MODULE TI USE HOY LIVE INPUT NEOYAR JONOO NORMALY INPUT FUNCTION USE KORLE POGRAM OPEKHA KORE
                                                        #---INPUT ER JONOO BUT EI CASE E KORE NA 

            key=msvcrt.getch()                          #--CHEEK KORA HOCHE KI TIPLO PLAYER ETA EKTA SYTAX SO NOT CHANGEABLE ETA BITE E ANSAWER DEY AND SPACE ER BITE IS b" "
            if key==b" ":
                status=engine.jump(i,j)                 #JUMP FUNTION CALL KORA HOCHE JUMP KORAR SOMOY O COLLISIN KORTE PARE SE KHETRE COLITION HOLE GAME THAMA BE

        status = engine.move(i, j)                      #---DDINO KE MOVE KORA NO HOCHE 
    
        engine.obj_makeing(j)                           #---OBJECT BANIYE NEOYA HOCHE BHOBISWAT ER JONNO 
        engine.obj_reset(i, j)                          #---OBJET RESET KORA HOCHE PORER BAR JATE OBJECT BANANO JAY 
        render(score)
        score+=1
        time.sleep(0.1)                                 #---MECINE KE WAIT KORANO HOCHE JATE USER REACT KORAR SOMOY PAY
main()
