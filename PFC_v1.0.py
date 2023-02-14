# -*- coding: utf-8 -*-
"""
Created on Sun Feb 12 16:11:52 2023

@author: boyem
"""

#PIERRE PAPIER CISEAUX:

import random
choix_joueur=0
while choix_joueur<1 or choix_joueur>3:
    choix_joueur=int(input("1 Pour pierre \n2 pour feuille\n3 pour ciseaux\nChoissisez: "))
choix_machine=(random.randrange(1,4))
if choix_joueur==1 and choix_machine==2:
    print("Perdu")
elif choix_joueur==1 and choix_machine==3:
    print("Gagné")
elif choix_joueur==1 and choix_machine==1:
    print("Egalité")
if choix_joueur==2 and choix_machine==1:
    print("Gagné")
elif choix_joueur==2 and choix_machine==2:
    print("Egalité")
elif choix_joueur==2 and choix_machine==3:
     print("Perdu")
if choix_joueur==3 and choix_machine==1:
    print("Perdu")
elif choix_joueur==3 and choix_machine==2:
    print("Gagné")
elif choix_joueur==3 and choix_machine==3:
     print("Egalité")