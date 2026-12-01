import random

HO=random.randint(1, 15)
HELLO=random.randint(1, 30)
items = ["apple", "banana", "your-mother"]
pick_items = random.choice(items)

while True:
    try:
        HI=int(input("Choose ( 1 or 3)!"))
        break
    except ValueError:
        print ("Choose a number, bruv!")
        
    
while True:
    try:
        E = int(input("Choose(-1 or -2!)!"))
        break
    except ValueError:
        print ("Shoulda leaerned from last time, bruv!")
        
  
        
if HI == 1:
    print("Hello, SON")	
    print (pick_items)
elif HI == 3:
    print (random.randint(1, 10))
    print ("This was getting boring so I had to add something besides a number, eh?")
else:
    print ("Tonight...we shall steal... DA MOOOOOOOOON!")
    print (HELLO)
print ("Would you like to try again y/n?")
    
        
if E == -1:
    print(HO)
    print ("lord I'm running outta print ideas help me out here man")
elif E == -2:
    print ("Hey, it's santa clause, wishing ya a merry christmas yall!")
else:
    print("BANANAAAAAAA(In response to stealing the moon, that is)")
        