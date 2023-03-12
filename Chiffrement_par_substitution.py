# -*- coding: utf-8 -*-
"""
Created on Thu Feb 23 23:14:42 2023

@author: boyem
"""

import string
import random

alphabet=string.ascii_lowercase
dic={
}
i=1
for letter in alphabet:
    dic[letter]=i
    i+=1
original=dic.copy()
numbers=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26]


def Affichage(code):
   resultat = "".join(code)
   print(f"Voici votre code : {resultat}")


for key,val in dic.items():
    substitued=random.randint(0, 1)
    if substitued==0:
        random_val=random.choice(numbers)
        
        # On récupére la valeur de la clé échangé:
        key_of_subsitued_val=[k  for (k, v) in dic.items() if v == random_val]
        key_of_subsitued_val= key_of_subsitued_val[0]
        # On échange les deux
        dic[key],dic[key_of_subsitued_val]=random_val,val


print(original)
print(dic) 
for key,val in dic.items():
    original_value=[k  for (k, v) in original.items() if v == val]
    dic[key]=original_value[0]
dic[" "]=" "
print(dic)

message=input("Entrez votre message: ")
words=[]
for word in message:
    words.append(word)
image=[]
for char in words:
    image.append(dic[char])   
Affichage(image) 

def Decodage():
    message=input("Entre votre message à déchiffrer: ")
    key_choice=input("Comment voulez importer la clé:\n")