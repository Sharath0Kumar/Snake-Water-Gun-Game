'''
1 for snake
-1 for water
0 for gun
'''

import random

computer = random.choice([1, -1, 0])
youStr = input("Enter your Choice : ")
youDict = {"s": 1, "w": -1, "g": 0}
reverseDist  = {1:"Snake", -1 : "Water", 0 : "Gun"}
you = youDict[youStr]

print(f"Your Choice : {reverseDist[you]} \nComputer Choice : {reverseDist[computer]}")


if(computer == you):
    print("It's a Tie !!")

# else :
#     if (computer == -1 and you == 1):
#         print("You Win !!")
#     elif (computer == -1 and you == 0):
#         print("You Lose !!")
#     elif (computer == 1 and you == -1):
#         print("You Lose !!")
#     elif (computer == 1 and you == 0):
#         print("You Win !!")
#     elif (computer == 0 and you == 1):
#         print("You Lose !!")
#     elif (computer == 0 and you == -1):
#         print("You Win !!")
#     else :
#         print("Something went wrong !!")


if((computer - you) == -1 or (computer - you) == 2):
    print("You Lose !!")
else : 
    print("You Win !!")