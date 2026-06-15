import time
import numpy as np
import sys

#Delay printing

def delay_print(s):
    #print one character at the time
    for c ins s:
        sys.stdout.write(c)
        sys.stdout.flush()
        time.sleep(0.05)
# Create the class

 class Pokemon:
       def __init__(self, name, types, moves, EVs, health= '===============')
            #save variable as attributes
            self.name = name
            self.types = types
            self.moves = moves
            self.attack, = EVs['ATTACK']
            self.defense, = EVs['DEFENSE']
            self.bars = 20

        def fight(self, Pokemon2)
        #allow 2 pokemon fight each other

        #print fight info
            print("-----------POKEMON BATTLE----------")
            print(f"\n{self.name}")
            print("TYPE/", self.types)
            print("ATTACK/", self.attack)
            print("ATTACK/", self.defense)
            print("LVL/", 3*(1+np.mean([self.attack,self.defense])))
            print("\nVS")
            print(f"\n{Pokemon.2name}")
            print(f"\n{self.name}")
            print("TYPE/", self.types)
            print("ATTACK/", self.attack)
            print("ATTACK/", self.defense)
            print("LVL/", 3*(1+np.mean([self.attack,self.defense])))
            print("\nVS")


if __name__== '__main__':
    pass