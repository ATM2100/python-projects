import diceRoller as dr
import cardFinder as cf

def simulation(name, defence, accuracy):
    block = [0]
    shields = dr.Droller(defence, block)
    rhs = [0, 0, 0]
    raw = cf.weaponFinder(name)
    pierce = 0

    section = raw.split("#####")

    dieList = section[2].split("\n")
    offence(dieList, rhs)

    print(block)
    print(rhs)

    #Add free bonuses
    
    # Guaranteed to have surge before calling surgeCalculator(list, list, int, list, int)
    if(rhs[2] > 0):
        surgeList = section[3].split("\n")
        surge = surgeList[1:len(surgeList) - 1]
        surgeCalculator(rhs, surge, pierce, block, accuracy) 

def offence(dieList, rhs):
    dice = dieList[1]

    diepool = [0, 0, 0, 0]
    melee = False

    for x in dice:
        if(x == "M"):
            melee = True

        if(x == "B"):
            diepool[0] += 1
        elif(x == "R"):
            diepool[1] += 1
        elif(x == "Y"):
            diepool[2] += 1
        elif(x == "G"):
            diepool[3] += 1
        else:
            pass

    dr.Oroller(diepool, rhs)

    if(rhs[0] == 0):
        print("Miss")
    elif(melee):
        print("Damage:", rhs[1], "\nSurges:", rhs[2])
    else:
        print("Range: ", rhs[0], "\nDamage:", rhs[1], "\nSurges:", rhs[2])

def surgeCalculator(rhs, surge, pierce, block, acc):
    if(rhs[2] > 0):
        for y in range(rhs[2]):
            bestValue = 0
            bestSurge = -1
            pval = 0
            hval = 0
            
            for x in surge:
                tempValue = 0
                if "h" in x:
                   tempValue += int(x[x.index("h") - 1])
                   hval = int(x[x.index("h") - 1])
                if "p" in x:
                    pval = int(x[x.index("p") - 1])
                    if(pval + pierce <= block[0]):
                        pass
                    else: #block[0] > all the pierce provided by this surge
                        pval = block[0] - pierce % pval
                    # the idea is that pval + pierce is bigger, you can subract what you pierce so that modding pval will give you the remainder and also ensure that pierce == block for future surges

                if tempValue > bestValue:
                    bestValue = tempValue
                    bestSurge = x
            
            rhs[1] += hval
            rhs[2] -= 1 if bestSurge >= 0 else 0

            # TODO: remove used surge, acc, max pierce in if statemtent, x is a string fix
                    


    print(bestValue)
