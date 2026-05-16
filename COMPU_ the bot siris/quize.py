#By SHAYAK 
#COMPU:the bot siris
#Qize
prize=0
lp=0
ll=2
skip=2
wc=0
rc=0
sk=0
q = [
    # --- BLOCK 1 ---
    [["Full form of RAM?", ["Read Access Memory", "Random Access Memory", "Run Allied Memory"], "B"], 
     ["Full form of ROM?", ["Read Only Memory", "Real Online Memory", "Reset Only Memory"], "A"]],
    
    [["Which is an Input Device?", ["Monitor", "Keyboard", "Printer"], "B"], 
     ["Which is an Output Device?", ["Mouse", "Scanner", "Monitor"], "C"]],
    
    [["1 Byte is equal to?", ["4 bits", "8 bits", "16 bits"], "B"], 
     ["1 Megabyte (MB) is?", ["1024 KB", "1000 KB", "1024 GB"], "A"]],
    
    [["Who is the Father of Computer?", ["Alan Turing", "Charles Babbage", "Bill Gates"], "B"], 
     ["First Electronic Computer was?", ["ENIAC", "UNIVAC", "ABACUS"], "A"]],
    
    [["Short cut for Copy?", ["Ctrl+V", "Ctrl+C", "Ctrl+X"], "B"], 
     ["Short cut for Paste?", ["Ctrl+P", "Ctrl+V", "Ctrl+S"], "B"]],

    # --- BLOCK 2 ---
    [["Which language is used for Web Design?", ["Python", "HTML", "C++"], "B"], 
     ["CSS is used for?", ["Database", "Logic", "Styling"], "C"]],
    
    [["Main circuit board of computer is?", ["CPU", "Motherboard", "Graphic Card"], "B"], 
     ["Which one is a System Software?", ["MS Word", "Windows", "Photoshop"], "B"]],
    
    [["Full form of URL?", ["Uniform Resource Locator", "Universal Radio Link", "United Road Line"], "A"], 
     ["Full form of IP?", ["Internet Page", "Internal Protocol", "Internet Protocol"], "C"]],
    
    [["Which is a Non-Volatile memory?", ["RAM", "Cache", "Hard Disk"], "C"], 
     ["Smallest unit of storage is?", ["Bit", "Byte", "Pixel"], "A"]],
    
    [["Binary value of decimal 5 is?", ["100", "101", "110"], "B"], 
     ["Binary value of decimal 10 is?", ["1010", "1111", "1001"], "A"]],

    # --- BLOCK3---
    [["Which layer is responsible for Routing?", ["Data Link", "Network", "Transport"], "B"], 
     ["Total layers in OSI Model?", ["5", "7", "9"], "B"]],
    
    [["Who created Python language?", ["Dennis Ritchie", "Bjarne Stroustrup", "Guido van Rossum"], "C"], 
     ["C language was developed at?", ["Microsoft", "Google", "Bell Labs"], "C"]],
    
    [["Which one is a NoSQL database?", ["MySQL", "Oracle", "MongoDB"], "C"], 
     ["SQL stands for?", ["Simple Query Language", "Structured Query Language", "System Quick Link"], "B"]],
    
    [["Time complexity of Binary Search?", ["O(n)", "O(log n)", "O(n^2)"], "B"], 
     ["Data structure with LIFO principle?", ["Queue", "Stack", "Array"], "B"]],
    
    [["Port number for HTTP?", ["21", "80", "443"], "B"], 
     ["Port number for HTTPS?", ["80", "443", "8080"], "B"]],

    #-- BLOCK 4 ---
    [["Which scheduling uses Time Quantum?", ["FCFS", "Round Robin", "SJF"], "B"], 
     ["Condition where two processes wait forever?", ["Deadlock", "Starvation", "Throttling"], "A"]],
    
    [["What is the size of IPv6 address?", ["32 bits", "64 bits", "128 bits"], "C"], 
     ["Address used by Data Link layer?", ["IP Address", "MAC Address", "Port Address"], "B"]],
    
    [["Which register holds the next instruction?", ["Accumulator", "Program Counter", "Instruction Reg"], "B"], 
     ["Memory between CPU and RAM?", ["SSD", "Cache", "Register"], "B"]],
    
    [["Complexity of Quick Sort (Worst case)?", ["O(n log n)", "O(n^2)", "O(log n)"], "B"], 
     ["Which tree is self-balancing?", ["Binary Tree", "AVL Tree", "B-Tree"], "B"]],
    
    [["Protocol used for sending Emails?", ["FTP", "SMTP", "POP3"], "B"], 
     ["Full form of DNS?", ["Data Name System", "Domain Name System", "Digital Net Service"], "B"]],

     #--- BLOCK 5 --
    [["Which one is a functional language?", ["Java", "Haskell", "PHP"], "B"], 
     ["Mechanism to prevent Kernel crashing?", ["Paging", "Interrupts", "System Calls"], "C"]],
    
    [["Standard size of a Disk Block?", ["2 KB", "4 KB", "8 KB"], "B"], 
     ["Page Table is stored in?", ["Cache", "Main Memory", "Hard Disk"], "B"]],
    
    [["Algorithm used for Page Replacement?", ["LRU", "SJF", "Dijkstra"], "A"], 
     ["Shortest Path algorithm is?", ["Kruskal", "Dijkstra", "Prim"], "B"]],
    
    [["Which is a compiled language?", ["Python", "JavaScript", "C++"], "C"], 
     ["Interpreted language example?", ["Java", "Python", "Swift"], "B"]],
    
    [["Bitwise XOR of 5 (101) and 3 (011)?", ["6 (110)", "4 (100)", "7 (111)"], "A"], 
     ["Left shift of 4 by 1 (4<<1)?", ["2", "8", "16"], "B"]],

    # -- BLOCK 6 ---
    [["Which NP-complete problem involves finding a path?", ["Traveling Salesman", "Binary Search", "Sorting"], "A"], 
     ["Who proposed the 'P vs NP' problem?", ["Stephen Cook", "Alan Turing", "John von Neumann"], "A"]],
    
    [["Which logic gate is known as a Universal Gate?", ["AND", "NAND", "OR"], "B"], 
     ["How many NAND gates to make an AND gate?", ["2", "3", "4"], "A"]],
    
    [["Default subnet mask for Class C IP?", ["255.0.0.0", "255.255.0.0", "255.255.255.0"], "C"], 
     ["Range of Class A IP addresses?", ["1-126", "128-191", "192-223"], "A"]],
    
    [["Which sorting algorithm is stable by default?", ["Merge Sort", "Quick Sort", "Heap Sort"], "A"], 
     ["Best case time complexity of Bubble Sort?", ["O(n)", "O(n log n)", "O(n^2)"], "A"]],
    
    [["Total bits in an IPv4 address?", ["32", "64", "128"], "A"], 
     ["Which protocol works at the Transport Layer?", ["IP", "TCP", "HTTP"], "B"]]
] 
for i in range(len(q)):
    f=0
    z=0
    print(f"\a Question no {i+1}")
    print(q[i][0][0])
    print(f"A>{q[i][0][1][0]} B>{q[i][0][1][1]} C>{q[i][0][1][2]}")

    if i>=5:
        if ll>0:
            print("Do you want to change this question? \nEnter y/n:")
            qc=input().lower()
            if(qc=="y"):
                print(q[i][1][0])
                print(f"A>{q[i][1][1][0]} B>{q[i][1][1][1]} C>{q[i][1][1][2]}")
                z=1
                ll-=1
    if i>=10:
        if skip>0:
            print("Do you want to skip this question? \nEnter y/n:")
            sc=input().lower()
            if(sc=="y"):
                print("Question skipped!")
               
                sk+=1 
                skip-=1
                f=1
    if f == 0:
        while True:
            ans = input("Your answer (A/B/C): ").upper()
            if ans=="A" or ans=="B" or ans=="C":
                
        
                if ans == q[i][z][2]: 
                    lp = lp + 1
                    rc+=1

                else:
                    print(f"Wrong! The correct answer was: {q[i][z][2]}")
                    lp=lp-.5
                    wc+=1
                break
            else:
                 print(" WRONG CHOISE ! Please enter a valid input.")
    
    d=i+1
    if(d%5==0):
        print(f"You have won {lp} chocolate(s) in this question block")
        prize=prize+lp
        lp=0
    print("Do you want to end game? y/n: ")
    ch=input()
    if(ch=="y"):
        break
    

print(f"You have won {prize} chocolate(s) in this quiz")
#A product by SHAYAK_ARROW
