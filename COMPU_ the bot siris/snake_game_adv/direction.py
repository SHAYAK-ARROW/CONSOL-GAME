import os,time
def main():
    while True:
        try:
            with open("direction.txt",'r') as file:
                direction=file.read().strip().lower()
        except:
            time.sleep(.2)
        if direction!="none":
                os.system("cls")
                while True:
                     dir=input("enter direction :")
                     if dir in ["w","a","s","d"]:
                          break
                 
                while True:
                    try:
                        with open("direction.txt",'w') as file:
                             file.write(dir) 
                             break
                    except:
                           time.sleep(.4)
       
main()