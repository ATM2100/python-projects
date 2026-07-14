## run with python3 -i diceRoller.py
## so that you can interact with the roller after running

import random

def Oroller(diepool, rhs):
    miss = False
    hearts = 0
    surge = 0

    for x in range(diepool[0]):
        y = random.randrange(1, 7)
        if(y == 1):
            miss = True
            rhs[0] = 0
        else:
            blueroll(y, rhs)


    if(miss == False):
        for x in (range(diepool[1])):
            redroll(random.randrange(1, 7), rhs) 
        for x in (range(diepool[2])):
            yellowroll(random.randrange(1, 7), rhs)
        for x in (range(diepool[3])):
            greenroll(random.randrange(1, 7), rhs)

def Droller(defense, block):
    for x in (range(defense[0])):
        brownroll(random.randrange(1, 7), block)
    for x in (range(defense[1])):
        greyroll(random.randrange(1, 7), block)
    for x in (range(defense[2])):
        blackroll(random.randrange(1, 7), block)


random.seed()

def blueroll(num, rhs):
    if(num == 2):
        rhs[0] += 2
        rhs[1] += 2
        rhs[2] += 1
    elif num == 3:
        rhs[0] += 3
        rhs[1] += 2
    elif num == 4:
        rhs[0] += 4
        rhs[1] += 2
    elif num == 5:
        rhs[0] += 5
        rhs[1] += 1
    else:
        rhs[0] += 6
        rhs[1] += 1
        rhs[2] += 1


def redroll(num, rhs):
    if(num == 1):
        rhs[1] += 1 
    if(num == 2):
        rhs[1] += 2
    if(num == 3):
        rhs[1] += 2
    if(num == 4):
        rhs[1] += 2
    if(num == 5):
        rhs[1] += 3
    if(num == 6):
        rhs[1] += 3
        rhs[2] += 1
    
    
 
def yellowroll(num, rhs):
    if(num == 1):
        rhs[1] += 1
        rhs[2] += 1
    if(num == 2):
        rhs[0] += 1
        rhs[1] += 1
    if(num == 3):
        rhs[1] += 2
    if(num == 4):
        rhs[0] += 1
        rhs[2] += 1
    if(num == 5):
        rhs[1] += 2
        rhs[2] += 1
    if(num == 6):
        rhs[0] += 2
        rhs[1] += 1
    
  
def greenroll(num, rhs):
    if(num == 1):
        rhs[1] += 1
    if(num == 2):
        rhs[0] += 1
        rhs[1] += 1
    if(num == 3):
        rhs[2] += 1
    if(num == 4):
        rhs[0] += 1
        rhs[2] += 1
    if(num == 5):
        rhs[1] += 1
        rhs[2] += 1
    if(num == 6):
        rhs[0] += 1
        rhs[1] += 1
        rhs[2] += 1
    
    
def brownroll(num, block):
    if num <= 3:
        block[0] += 0 
    elif num <= 5:
        block[0] += 1
    else:
        block[0] += 2


def greyroll(num, block):
    if num == 1:
        block[0] += 0 
    elif num <= 4:
        block[0] += 1
    elif num == 5:
        block[0] += 2
    else:
        block[0] += 3

def blackroll(num, block):
    if num == 1:
        block[0] += 0 
    elif num <= 4:
        block[0] += 2
    elif num == 5:
        block[0] += 3
    else:
        block[0] += 4
