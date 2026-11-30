#Variable
HELLO=0
HI=-1
#if else statement
if HELLO==1:
    print ("Hello,world!")
elif HELLO==0:
    print ("I'm sad!")
else:
    print ("I'm happy!")
    
if HI==-1:
    print ("you win!")
else:
    print ("you loose!")
    
import random

number = random.randint(1, 30)

if number  in (1, 2, 24):
    print ("I'm a dad")
elif number in(2, 4, 17):
    print ("I'm your mother!")
else:
    print ("Haha tricked ya!")
