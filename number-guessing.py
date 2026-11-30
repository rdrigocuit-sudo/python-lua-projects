import random 

tries = 0


number = random.randint( 1, 55)
print ("I am considering a number between 1 and 55")
while True:
    try:
        guess = int(input("take a guess!"))
    except ValueError:
        print("that ain't valid! How bout you try a number eh bruv?")
        continue

    tries += 1
    
        
    if guess < number:
        print ("TOO LOW! HAHA LOSER-")
    elif guess > number:
        print ("TOO HIGH! HAHA LOSER-")
    else: 
        print (f"you finally succeded! hip hip hooray! It took you {tries} tries!")
   
        break
    if tries >= 5:
        print(f"sorry! you loose! You took too long {tries} tries!")
        
        break