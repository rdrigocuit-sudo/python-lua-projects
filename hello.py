#CALL RANDOM
import random

#Variable
HELLO=int(input("pick a number(1 or 0)!:"))
HI= int(input("pick a number (-1 or 1)!:"))
ME=random.randint(1, 10)
#if else statement
if HELLO==1:
    print ("Hello,world!")
elif HELLO==0:
    print ("I'm sad!")
    print(ME)
else:
    print ("I'm happy!")
    
if HI==-1:
    print ("you win!")
else:
    print ("you loose!")
    

number = random.randint(1, 25)

if number  in (1, 2, 24):
    print ("I'm a dad")
elif number in(5, 8, 17):
    print ("I'm your mother!")
else:
    print ("Haha tricked ya!")
