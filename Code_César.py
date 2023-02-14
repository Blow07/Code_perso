# -*- coding: utf-8 -*-
"""
Created on Sat Feb 11 14:54:57 2023

@author: boyem
"""
# Algorithme code de César:
    
import string
    
""" A améliorer avec des lettres de l'alphabet et faire le chemin inverse"""
alphabet=string.ascii_lowercase
dic={
}
i=1
for letter in alphabet:
    dic[letter]=i
    i+=1
    
print(dic)
 

# Codage   
key=int(input("Ecrivez votre clé qui sera le nombre de décalage: "))
antécédent=[ int(num) for num in (input("Entrez votre code à coder séparé par des virgules: ").split(","))]

image=[]

for i in antécédent:
    if i+key>26:
        # Au cas où la clé est > à 26
        if (i+key)%26==0:
            image.append(26)
        else:
            # On commence pas par 0 mais par 1 sinon j'ajouterai un -1
            image.append((i+key)%26)
    else:
        image.append(i+key)

code=[]
for v in image:
    for key,val in dic.items():
        if val==v:
            code.append(key)
        
print(f" Voici votre code en chiffres {image} et en lettres {code}")


    



