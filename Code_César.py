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
dic[" "]=0  
print(dic)
 

# Codage 
antécédent=[] 
words=[] 
key=int(input("Ecrivez votre clé qui sera le nombre de décalage: "))
message=input("Entre votre message: ")
for word in message:
    words.append(word)

for char in words:
    for keys,val in dic.items():
        if char==keys:
            antécédent.append(val)
image=[]

# Conversion de la clé en une bonne valeur peut importe le nombre saisi par l'utilisateur
if key<0 and key>-26:
    key=26+key # Ce n'est pas une "addition" key est négatif ici
elif key<-26:
    key=26+(key%26)

# Puisque 0 correspond aux espaces on n'y touche pas c moins galère
for i in antécédent:
    if i+key>26 and i!=0:
        # Au cas où la clé est > à 26
        if (i+key)%26==0 and i!=0:
            image.append(26)
        elif i!=0:
            # On commence pas par 0 mais par 1 sinon j'ajouterai un -1
            image.append((i+key)%26)
    elif i!=0:
        image.append(i+key)
    else:
        image.append(0)

code=[]
for v in image:
    for key,val in dic.items():
        if val==v:
            code.append(key)
        
print(f" Voici votre code {code}")




