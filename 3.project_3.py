# I have to make rock , paper and scissor game!

# my approach:

import random

choices1 = ('r' ,'p' ,'s')

hand_signs = random.choice(choices1)

if hand_signs == 'r':
   
   print("i'm choosing rock " , {"🪨"})

if hand_signs == 'p':
   
   print("i'm choosing paper" , {"📄"})

if hand_signs == 's':
   
   print("i'm choosing scissor" , {"✂️"})




while True:
 userin = input("Choose between these 3 - r , p , s : ").lower()

 

 if userin == "r":

    print(hand_signs)

 if userin == "p":

    print(hand_signs)

 elif userin == "s":
    
    print(hand_signs)

 else:

    print("invalid , Please type r , p or s")

 while True:


  if hand_signs == 'r':
    
   print("i'm choosing rock " , {"🪨"})

  if hand_signs == 'p':
   
   print("i'm choosing paper" , {"📄"})

  if hand_signs == 's':
   
   print("i'm choosing scissor" , {"✂️"})






