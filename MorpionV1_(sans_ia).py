# -*- coding: utf-8 -*-
"""
Created on Fri Jan 27 21:48:59 2023

@author: boyem
"""

import random
game=True

print("Voici le plateau")
plateau1=["0","1","2"]
plateau2=["3","4","5"]
plateau3=["6","7","8"]

def affiche_plateau():
    print(plateau1)
    print(plateau2)
    print(plateau3)
affiche_plateau()


def clear_table():
    global plateau1
    global plateau2
    global plateau3
    plateau1=["0","1","2"]
    plateau2=["3","4","5"]
    plateau3=["6","7","8"]
    case_used.clear()
    print("\n--------------------------------\n")
    print("Table de jeu nettoyé: 🧹🧹🧹")    
    affiche_plateau()
    

motif="X"
motif_machine="M"
case_used=[]

while game:
    # Tour joueur
    case_joueur=int(input("Choisissez une case: "))
    while case_joueur in case_used or case_joueur>8 or case_joueur<0:
        print("Case invalide ou déjà choisi")
        case_joueur=int(input("Choisissez une case: "))
    case_used.append(case_joueur)
    
    if case_joueur<3:
        plateau1[case_joueur]=motif
    elif case_joueur<6:
        plateau2[case_joueur-3]=motif
    elif case_joueur<9:
        plateau3[case_joueur-6]=motif
    affiche_plateau()
    
    # Tour machine
    case_machine=random.randrange(9)
    while case_machine in case_used:
        case_machine=random.randrange(9)
    case_used.append(case_machine)
        
    if case_machine<3:
        plateau1[case_machine]=motif_machine
    elif case_machine<6:
        plateau2[case_machine-3]=motif_machine
    elif case_machine<9:
        plateau3[case_machine-6]=motif_machine
    print("Tour machine: ")
    affiche_plateau()
    
    # Vérification
    if plateau1[0]==plateau1[1]==plateau1[2]==motif_machine or plateau2[0]==plateau2[1]==plateau2[2]==motif_machine or plateau3[0]==plateau3[1]==plateau3[2]==motif_machine or plateau1[0]==plateau2[0]==plateau3[0]==motif_machine or plateau1[1]==plateau2[1]==plateau3[1]==motif_machine or plateau1[2]==plateau2[2]==plateau3[2]==motif_machine or plateau1[0]==plateau2[1]==plateau3[2]==motif_machine or plateau1[2]==plateau2[1]==plateau3[0]==motif_machine:
        print("Partie terminé vous avez perdu !")
        flag=int(input("Voulez vous rejouer:\nOui: 1\nNon: 2\n"))
        if flag==1:
            game=True
            clear_table()
        else:
            game=False
           
    
    elif plateau1[0]==plateau1[1]==plateau1[2]==motif or  plateau2[0]==plateau2[1]==plateau2[2]==motif or plateau3[0]==plateau3[1]==plateau3[2]==motif or plateau1[0]==plateau2[0]==plateau3[0]==motif or plateau1[1]==plateau2[1]==plateau3[1]==motif or plateau1[2]==plateau2[2]==plateau3[2]==motif or plateau1[0]==plateau2[1]==plateau3[2]==motif or plateau1[2]==plateau2[1]==plateau3[0]==motif:
        print("Partie terminé vous avez gagné !")
        flag=int(input("Voulez vous rejouer:\nOui: 1\nNon: 2\n"))
        if flag==1:
            game=True
            clear_table()
        else:
            game=False
           
        
   
       
    
        
            
        
        
        
        
        
        
        
        
        
    