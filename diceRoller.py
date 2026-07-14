## run with python3 -i diceRoller.py
## so that you can interact with the roller after running

import random

def roller(sides, number):
    print(number, "d", sides, sep="")
    for x in range(number):
        print(random.randrange(1, sides))

random.seed()
