# -*- coding: utf-8 -*-
"""
Created on Sun Feb 12 16:14:01 2023

@author: boyem
"""

# DEVINE MON NOMBRE:

import random 
first_number=random.randrange(10)
second_number=random.randrange(10,50)
print(f"Votre nombre se situe entre {first_number} et {second_number}")
a_trouver=random.randrange(first_number,second_number)
score=0
while True:
    joueur=int(input("Entrez votre nombre: "))
    if joueur>a_trouver:
        print("C'est plus bas")
        score+=1
    if joueur<a_trouver:
        print("C'est plus haut")
        score+=1
    if joueur==a_trouver:
        print("Vous avez gagné, bravo !")
        break
print(f"Votre score est de {score}")