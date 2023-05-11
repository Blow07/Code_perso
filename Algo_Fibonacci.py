# -*- coding: utf-8 -*-
"""
Created on Tue Feb 14 19:31:28 2023

@author: boyem
"""

# FIBONACI:

first_term=0
second_term=1
indice=int(input("Entrez l'indice a determiner: "))

jour=2

for i in range(indice-1):
    
    sum=first_term+second_term
    
    first_term=second_term
    second_term=sum
    jour+=1
    
    print(second_term/first_term)
        
    
print(sum)
    
   