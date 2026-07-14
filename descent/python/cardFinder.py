

def weaponFinder(name):
    f = open("cards/items/weapons.md")
    line = f.readline()
    weapon = ""

    while line:
        if name in line:
            weapon += line
            line = f.readline()
            # The last \n in the weapons file is important
            while line != "\n":
                weapon += line
                line = f.readline()
            
        line = f.readline()

    f.close()
    return weapon



def weaponList():
    f = open("cards/items/weapons.md")
    line = f.readline()

    while line:
        # "#### " is always going to be a name
        if "####" in line and "#####" not in line:
            print(line[5:], end="")
        line = f.readline()

    f.close()


def weaponExpList(name):
    f = open("cards/items/weapons.md")
    line = f.readline()
    
    while line:
        if name in line:
            line = f.readline()
            while "end" not in line:
                # "#### " is always going to be a name
                if "####" in line and "#####" not in line:
                    print(line[5:], end="")
                line = f.readline()
        else:
            line = f.readline()

    f.close()
