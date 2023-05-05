# -*- coding: utf-8 -*-
"""
Created on Tue Feb 14 19:31:28 2023

@author: boyem
"""

# FIBONACI:

nombre=int(input("Entrez le nombre de termes de la suite à afficher: "))
first_number=0
sum=1
print(f"Les premiers {nombre} de la terme de fibonnaci sont:\n0\n1")
for i in range(nombre-1):
    
   
    first_number2=sum
    sum=sum + first_number
    first_number=first_number2
    print(sum)
    
   
# Affichage en fonction du nombre de jours
nombre=int(input("Entrez une valeur: "))
print(f"Les {nombre} de machine infestés sont:\n0 machines : jour 1\n1 machines : jour 2  ")
first_number=0
sum=1
jour=2
flag=True
for i in range(nombre):
    jour+=1
    first_number2=sum
    sum=sum + first_number
    first_number=first_number2
    print(sum,"machines ; jour ",jour)
    
    if sum>=1000 and flag==True:
        
        print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
        print(sum,"machines ; jour ",jour)
        flag=False

    if sum>=1000000:
        print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
        print(sum,"machines ; jour ",jour)
        break
    
# Convergence:
nombre=int(input(("Entrez une valeur grande")))
first_number=0
sum=1

    
   