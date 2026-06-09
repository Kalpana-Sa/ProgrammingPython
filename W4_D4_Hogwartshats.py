#Name:Kalpana Samaraweera Mudalige

import msvcrt
import random

# Generate a random number between 1 and 4
house_number = random.randint(1, 4)

# Assign houses based on the generated number
if house_number == 1:
    print("You are assigned to Gryffindor!")
elif house_number == 2:
    print("You are assigned to Hufflepuff!")
elif house_number == 3:
    print("You are assigned to Ravenclaw!")
elif house_number == 4:
    print("You are assigned to Slytherin!")

msvcrt.getch()