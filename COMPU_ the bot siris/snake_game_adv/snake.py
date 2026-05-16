import os,random,time
def printing(grid, snake):
    
    output = "" 
    for i in range(15):
        line = ""
        for j in range(30):
            
            if i == 0 or i == 14:
                line += "-"
            elif j == 0 or j == 29:
                line += "|"
             
            elif [i, j] in snake:
                if [i, j] == snake[0]:
                    line += "="  
                else:
                    line += "-" 
            elif grid[i][j] == 2:
                line += "*"
            
            else:
                line += " "
        output += line + "\n"
    print(output)
def user_input(not_possible_direction,last_dir):
    
    while True:
         while True:
             try:
                 with open("direction.txt","r")as file:
                     dirextion=  file.read().lower().strip()
                     break
             except:
                 time.sleep(.2)
         
         if dirextion=="":
             dirextion= last_dir
         
         if dirextion =="w" or dirextion =="a" or dirextion =="s" or dirextion =="d":
            if dirextion == not_possible_direction:
                 return last_dir, not_possible_direction, last_dir
                 
            else:
                last_dir= dirextion
                if dirextion=="w":
                    not_possible_direction="s"
                elif dirextion=="s":
                    not_possible_direction="w"
                elif dirextion=="a":
                    not_possible_direction="d"
                elif dirextion=="d":
                    not_possible_direction="a"
            return dirextion,not_possible_direction,last_dir
         else:
             print("Wrong input")
def creat():
     grid=[]
     for i in range(15):
         row=[]
         for j in range(30):
             row.append(" ")
         grid.append(row)
     snake=[[5, 5], [5, 4], [5, 3]]
     
     return grid,snake

def move(grid,snake,dirextion,flag): 
    snake1=snake.copy()
    x=snake1[0][0]
    y=snake1[0][1]
    if dirextion=="w":
        dx=-1
        dy=0
    elif dirextion=="a":
        dx=0
        dy=-1
    elif dirextion=="s":
        dx=1
        dy=0
    elif dirextion=="d":
        dx=0
        dy=1
    if 0 <= x+dx < 14 and 0 <= y+dy < 29:
        if [x+dx, y+dy] in snake1:
            input("Collision with own body!")
            exit()
        elif grid[x+dx][y+dy]==" ":
             snake1.insert(0,[x+dx,y+dy])
             snake1.pop()
             snake=snake1
             return grid,snake, flag
        elif grid[x+dx][y+dy]==2:
             snake1.insert(0,[x+dx,y+dy])
             snake=snake1
             flag=0
             grid[x+dx][y+dy]=" "
             return grid,snake,flag
        else:
             while True:
                 try:
                     with open("direction.txt",'w') as file:
                         file.write("none")
                         break 
                 except: 
                     time.sleep(.1)
             input("Collision with won")


    else:
         input("Collision With border ")
         while True:
             try:
                 with open("direction.txt",'w') as file:
                     file.write("none") 
                     break
             except:
                 time.sleep(.1)
         exit()

        

              


def apple(grid,snake,flag):
    if flag==0:
        while True:
          r=random.randint(1,13)
          c=random.randint(1,28)
          if [r,c] not in snake:
            grid[r][c]=2
            flag=1
            return grid,flag
    return grid, flag







def main():
    grid,snake=creat()
      
            
    with open("direction.txt",'w') as file:
                     file.write("d") 
             
    dirextion=last_dir="d"
    not_possible_direction="a"
    os.system("start cmd /k py direction.py")
    flag=0
    time.sleep(1)
    while True:
        os.system("cls")
        grid,flag=apple(grid,snake,flag)
        printing(grid,snake)
        
        dirextion,not_possible_direction , last_dir =user_input(not_possible_direction,last_dir)
        grid,snake,flag=move(grid,snake,dirextion,flag)
        time.sleep(.5)
         
        
main()