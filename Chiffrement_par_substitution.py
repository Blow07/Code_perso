# -*- coding: utf-8 -*-
"""
Created on Thu Feb 23 23:14:42 2023

@author: boyem
"""

import string
import random
import ast
from Lecture_bigrammes import Bigrammes
import matplotlib.pyplot as plt
from decimal import Decimal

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


def Affichage(code,flag):
   resultat = "".join(code)
   if flag!="don t print":
       print(f"Voici votre code : {resultat}")
   return resultat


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
    Affichage(image,"prin t") 

def Decodage(message_input,key_input,flag):
    
    if key_input==None:
        key_input=input("Entrez votre clé dictionnaire: ")
        message_input=input("Entre votre message à déchiffrer: ")
        key_input=ast.literal_eval(key_input)
        
    image=[]
    for letter in message_input:
        for key,val in key_input.items():
            if val==letter:
                image.append(key)
                
    return Affichage(image,flag)
    
    
# Quelques graphiques statistiques:
x = [i for i in range(1,27)]

y = [17.35,8.2,7.93,7.53,7.17,6.99,6.65,5.92,5.73,5.53,4.01,3.33,2.97,2.92,1.39,1.09,1.08,1.04,0.93,0.92,0.47,0.34,0.31,0.1,0.06,0.03]

labels = ["E","A","S","I","N","T","R","L","U","O","D","C","M","P","V","G","F","Q","H","B","X","J","Y","Z","K","W"]

dico_proba_letters={"e":17.35,"a":8.2,"s":7.93,"i":7.53,"n":7.17,"t":6.99,"r":6.65,"l":5.92,"u":5.73,"o":5.53,"d":4.01,"c":3.33,"m":2.97,"p":2.92,"v":1.39,"g":1.09,"f":1.08,"q":1.04,"h":0.93,"b":0.92,"x":0.47,"j":0.34,"y":0.31,"z":0.1,"k":0.06,"w": 0.03}

plt.bar(x,y, tick_label = labels, width = 0.8, color = ['red', 'green',"yellow","purple","orange","blue"])
plt.xlabel('x')
plt.ylabel('y')
plt.title('Normal frequency letters')
plt.show()    
    
    

def Dico_départ(message_input,dico_proba_letters):
    # On calcule la fréquence des lettres
    dico_frequencies={}
    total_letters = len([c for c in message_input if c != ' '])
    for letter in message_input:
        if letter!=" " and letter not in dico_frequencies:
            frequency = message_input.count(letter) / total_letters
            dico_frequencies[letter] = frequency

    
   # là je tente de trier le dico avec sorted avant de faire l'association
    dico_frequencies = dict(sorted(dico_frequencies.items(), key=lambda item: item[1],reverse=True))
    print(dico_frequencies)
    
    #Association
    dico_depart={}
    
    # j'ajoute les lettres qui manquent avant de faire l'association
    remaining_letters=[l for l in alphabet if l not in dico_frequencies]
    for el in remaining_letters:
        dico_frequencies[el]="Bof"
    
    
    for key_p in dico_proba_letters.keys():
        for key_f in dico_frequencies.keys():
            dico_depart[key_p]=key_f
     
            del dico_frequencies[key_f]
            break
        
    dico_depart[" "]=" "   
    print(dico_depart)
    return dico_depart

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
        elif val=="0%":
            produit=produit*Decimal("0.001")
    log_produit = Decimal.log10(produit)
    N=len(text)
    ps=(log_produit/N)*10
    return ps
    
def Permutation(dic):
    
    dic_permut=dic.copy()
    list_of_value=list(dic.values())
    first=""
    second=""
    while first==second or first==" " or second==" ":
        first=random.choice(list_of_value)
        second=random.choice(list_of_value)
   
    dic_permut[first],dic_permut[second]=dic_permut[second],dic_permut[first]
    
    print(dic_permut)
    
    return dic_permut
    
    
# Trying to use the MARKOV CHAIN MONTE CARLO (MCMC) Algorithm  
def Attaque_Subs():
    message_input=input("Entre votre message à déchiffrer: ")
    dico_start=Dico_départ(message_input,dico_proba_letters)
    sortie=Decodage(message_input=message_input,key_input=dico_start,flag="don t print")
    
    plausibilite=Calculate_pls(sortie)
    print("Decodage reussi avec un score de: ",plausibilite ,sortie)
    
    
    # Algorithme de Metropolis
    #Initialisation
    counter=0 # Servira a determiner le nombre de fois qu'une probabilité à le droit de stagner avant d'entrer dans la deuxiéme boucle
    phras=[] # Ici on met toutes les phrases obtenus a chaque fois que la plausibilité augmente, à la fin on affiche la derniére obtenue
    balise="" 
    global dico_start_copy # Ces deux derniers permettent de savoir si la deuxiéme chance à améliorer la plausibilité et si c'est le cas au continu avec le dictionnaire qui la permit sinon on reprend le dictionnaire obtenu lors de la 1ere boucle 
    
    for i in range(50000): 
        
        if balise=="keep":
            dico_start=dico_start_copy
           
            
        print(dico_start,"----------------")
            
        new_dico=Permutation(dico_start)
        sortie=Decodage(message_input, new_dico, flag="don t print")
        
        print(Calculate_pls(sortie),plausibilite)
       
        if Calculate_pls(sortie)>plausibilite:
            plausibilite=Calculate_pls(sortie)
            dico_start=new_dico
            phras.append(sortie)
            counter=0
            
        else:
            counter+=1
            
        # Deuxiéme chance  
        if counter>1000 and (plausibilite-Calculate_pls(sortie))<=3.5: # Si la permutation n'as pas trop agravé la sortie et que les probabilités stagnent on tente de continuer avec ce dictionnaire
        
            dico_start_copy=dico_start.copy() # On garde en mémoire le dictionnaire de début au cas où la deuxieme chance n'aboutit pas
            dico_start=new_dico # On commence à permuter avec ce dictionnaire même si elle vient d'aggraver la plausibilité (Principe de Metropolis)
            counter=0
            for i in range(40):
                 
                 
                 print(dico_start,"----------------")
                 new_dico=Permutation(dico_start)
                 sortie=Decodage(message_input, new_dico, flag="don t print")
                 
                 print(Calculate_pls(sortie),plausibilite,"EN ESSAI")
                 
                 balise="don t keep dico"
              
                
                 if Calculate_pls(sortie)>plausibilite:
                     plausibilite=Calculate_pls(sortie)
                     dico_start=new_dico
                     phras.append(sortie)
                     
                     balise="keep"
                     
    
                     break
                 
    
    print(phras[-1])

Codage()
"""le soleil se levait lentement a lhorizon illuminant le ciel de teintes chaudes et dorees les oiseaux commençaient a chanter doucement annoncant larrivee dune nouvelle journee au loin on pouvait entendre le bruit de leau qui coulait dans la riviere apportant un calme apaisant a latmosphere matinale"""
Calculate_pls("wqsjqdr cmck mil dsm zhraim mcrklm zarfaklmemsl ms frascaki gdk omvrakl mlrm aiimp nqsx zqdr gdm eqs ksokcm om zrqwawknklm akl dsm vanmdrm aiimp znadikwnm wqs ms vrak jm sm iaki zai gdqk mcrkrm omiqnm")            
Calculate_pls("vonlosq ueui ect sne phqace euqite paqfaitewent en fqanuaic rsi debqait etqe accez kong posq rse won indiue de pqovavikite ait sne bakesqe accez pkascivke von en bqai le ne caic pac rsoi euqiqe decoke")
Calculate_pls("bonjour ceci est une phrase ecrite parfaitement en francais qui devrait etre assez long pour que mon indice de probabilite ait une valeure assez plausible bon en vrai je ne sais pas quoi ecrire desole mais je pense bien que cette facon de travailler ou d ecrire du code ne correspond pas a la meilleure du coup j en ai marre") #Decodage(message_input=None, key_input=None, flag=None)
Attaque_Subs()
