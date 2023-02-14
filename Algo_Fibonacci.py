# -*- coding: utf-8 -*-
"""
Created on Tue Feb 14 19:31:28 2023

@author: boyem
"""

# FIBONACI:

nombre=int(input("Entrez le nombre de chiffres à afficher: "))
first_number=0
sum=1
print(f"Les {nombre} premiers nombres de la suite de fibonnaci sont:\n0,  ")
for i in range(nombre-1):
    first_number2=sum
    sum=sum + first_number
    first_number=first_number2
    print(sum)