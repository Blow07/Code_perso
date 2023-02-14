# -*- coding: utf-8 -*-
"""
Created on Tue Feb 14 19:32:16 2023

@author: boyem
"""

# DICHOTOMIE

import random
import numpy as np
min=random.randrange(1,100)
max=random.randrange(min+1,101)
pas=random.randrange(1,4)
tableau=np.arange(min,max,pas)
print(max,min,pas)
print(tableau,"\n")
a_trouver=tableau[random.randrange(len(tableau))]
print(a_trouver)
nb_machine=0
while nb_machine!=a_trouver:
    nb_machine=(tableau[0]+tableau[-1])//2
    if a_trouver<nb_machine:
        tableau=tableau[0:len(tableau)//2]
        print(tableau)
    elif a_trouver>nb_machine:
        tableau=tableau[len(tableau)//2:]
        print(tableau)
    else:
        break
print(f"Le nombre machine est {nb_machine} et le nombre à trouver est {a_trouver}")
