import time
import random

#BigCalc by Venture Studios
#Credits: Raslan for making everything.

print("Big Calculator")
print("\n")
print("\n")
list = [1,2,3]
time.sleep(random.choice(list))
print("Would you like to install the Big Calculator? (y/n)")
installline = input("> ")
if installline == "y":
    print("Installing...")
    list = [3,5,9]
    time.sleep(random.choice(list))
    Name = input("What is your name? >")
    print("Loading...")
    time.sleep(random.choice(list))

    while True:
        print("Use help for the general commands of the calculator.") 
        calccmdline = input(Name + "@root >")
        if calccmdline == "help":
            print("A star(*) next to a command means that it is disabled.")
            print("\n")
            print("add - Combines 2 Numbers.")
            print("mult - Times 2 Numbers.")
            print("div - Divides 2 numbers.")
            print("sub - Subtracts 2 numbers.")
            print("startgraphweb - Leads to a website using a graph calculator")
            print("startgraph* - makes a graph using simple equations (e.g. y = 3x)")
            print("startgeocalweb - Leads to a website using a geometrical calculator.")
            print("startgeocal* - Makes a geometrical equation and shows it on the cmd")
            print("\n")
            print("Commands to be added in the future of the making of bigcalc")
        elif calccmdline == "add":
            numadd = int(input("enter first num > "))
            numadd2 = int(input("enter second num > "))
            print(numadd + numadd2)
        elif calccmdline == "mult":
            nummult = int(input("enter first num > "))
            nummult2 = int(input("enter second num > "))
            print(nummult * nummult2)
        elif calccmdline == "div":
            numdiv = int(input("enter first num >"))
            numdiv2 = int(input("enter second num > "))
            print(numdiv / numdiv2)
        elif calccmdline == "sub":
            numsub = int(input("enter first num > "))
            numsub2 = int(input("enter sec num >"))
            print(numsub - numsub2)
        elif calccmdline == "startgraphweb":
            print("GeoGebra offers mathematical tools, use it. (Not Sponsered.)")
            print("\n")
            print("https://www.geogebra.org/graphing")
            print("Use website above.")
        elif calccmdline == "startgraph":
            print("*COMMAND DOES NOT WORK, ANY INPUT WILL MAKE IT BREAK AND RETURN YOU TO THE CMD LINE.")
            print("                     | 10")
            print("                     | 9")
            print("                     | 8")
            print("                     | 7")
            print("                     | 6")
            print("                     | 5")
            print("                     | 4")
            print("                     | 3")
            print("                     | 2")
            print("                   0 | 1")
            print("---------------------+----------------------")
            print("10 9 8 7 6 5 4 3 2 1 | 1 2 3 4 5 6 7 8 9 10")
            print("                     | 2")
            print("                     | 3")
            print("                     | 4")
            print("                     | 5")
            print("                     | 6")
            print("                     | 7")
            print("                     | 8")
            print("                     | 9")
            print("                     | 10")
            print("\n")
            graphcmdline = input("Choose X or Y or Y = X? (in lowercase): ")
            if graphcmdline == "x":
                graphxcmdline = input("Where would you want the X Value to be?")
        elif calccmdline == "startgeocalweb":
            print("GeoGebra offers mathematical tools, use it. (Not Sponsered.)")
            print("\n")
            print("https://www.geogebra.org/geometry")
            print("Use website above.")

                

        

