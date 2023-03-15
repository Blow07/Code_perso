# -*- coding: utf-8 -*-
"""
Created on Thu Feb 23 23:14:42 2023

@author: boyem
"""

import string
import random
import ast
from Lecture_bigrammes import Bigrammes
import math
import matplotlib.pyplot as plt
from decimal import Decimal, InvalidOperation

# Initialisation
bigrammes=Bigrammes()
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


def Codage():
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
    # Transformation compléte du dictionnaire de substitution ou dic 
    for key,val in dic.items():
        original_value=[k  for (k, v) in original.items() if v == val]
        dic[key]=original_value[0]
    dic[" "]=" "
    print(dic)
    
    # recupération de chaque lettre
    message=input("Entrez votre message: ")
    words=[]
    for word in message:
        words.append(word)
    image=[]
    for char in words:
        image.append(dic[char])   
    Affichage(image) 

def Decodage():
    message_input=input("Entre votre message à déchiffrer: ")
    key_input=input("Entrez votre clé dictionnaire: ")
    dic_key_input=ast.literal_eval(key_input)
    image=[]
    for letter in message_input:
        for key,val in dic_key_input.items():
            if val==letter:
                image.append(key)
                
    Affichage(image)

def Fin_The_E(message_input):
    flag=[0]
    for letter in message_input:
        if letter!=" ":
            occurences=message_input.count(letter)
            flag=[occurences,letter] if occurences>flag[0] else flag 
            
    return flag  


    
def Attaque_Subs():
    message_input=input("Entre votre message à déchiffrer: ")
    result=Fin_The_E(message_input)
    print(result)

    



# Quelques graphiques statistiques:
x = [i for i in range(1,27)]

y = [17.35,8.2, 7.93,7.53,7.17,6.99,6.65,5.92,5.73,5.53,4.01,3.33,2.97,2.92,1.39,1.09,1.08,1.04,0.93,0.92,0.47,0.34,0.31,0.1,0.06,0.03]

labels = ["E","A","S","I","N","T","R","L","U","O","D","C","M","P","V","G","F","Q","H","B","X","J","Y","Z","K","W"]

plt.bar(x,y, tick_label = labels, width = 0.8, color = ['red', 'green',"yellow","purple","orange","blue"])
plt.xlabel('x')
plt.ylabel('y')
plt.title('Normal frequency letters')
plt.show()


# Calcul du score de plausibilité d'une phrase:
# Formule: pls=1/N*log(somme des pi) ou pi=probabilité digrammes    

def Calculate_pls(text):
    pls_of_word=[]
    for i in range(len(text)-1):
        duals=text[i:i+2]
        duals=duals.upper()
        if duals in bigrammes:
            pls_of_word.append(bigrammes[duals])

    produit=Decimal('1')
    for val in pls_of_word:
        if val!="0%":
            produit=produit*Decimal(val[0:-1])
    log_produit = Decimal.log10(produit)
    N=len(text)
    ps=(log_produit/N)*10
    print(ps)
    return ps
    
        
   
Calculate_pls("wqsjqdr cmck mil dsm zhraim mcrklm zarfaklmemsl ms frascaki gdk omvrakl mlrm aiimp nqsx zqdr gdm eqs ksokcm om zrqwawknklm akl dsm vanmdrm aiimp znadikwnm wqs ms vrak jm sm iaki zai gdqk mcrkrm omiqnm")            
Calculate_pls("vonlosq ueui ect sne phqace euqite paqfaitewent en fqanuaic rsi debqait etqe accez kong posq rse won indiue de pqovavikite ait sne bakesqe accez pkascivke von en bqai le ne caic pac rsoi euqiqe decoke")
Calculate_pls("bonjour ceci est une phrase ecrite parfaitement en francais qui devrait etre assez long pour que mon indice de probabilite ait une valeure assez plausible bon en vrai je ne sis pas quoi ecrire desole")
       
            
            
            
            