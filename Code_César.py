# -*- coding: utf-8 -*-
"""
Created on Sat Feb 11 14:54:57 2023

@author: boyem
"""
# Algorithme code de César:
    
import string
    
alphabet=string.ascii_lowercase
dic={
}
i=1
for letter in alphabet:
    dic[letter]=i
    i+=1
dic[" "]=0  

# Affichage
def Affichage(code):
    resultat=[] 
    code.append(" ")
    chaine=""
    for letter in code:
        if letter!=" ":
            chaine=chaine+letter
        else:
            resultat.append(chaine)
            chaine=""
            
    resultat=" ".join(resultat)        
    print(f"Voici votre code:  {resultat}")
 

# Codage 
def Codage():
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
    if key>=26:
        key=key%26
    if key<0 and key>-26:
        key=26+key # Ce n'est pas une "addition" key est négatif ici
    elif key<-26:
        key=26-(-key%26)
    
    # Puisque 0 correspond aux espaces on n'y touche pas c moins galère
    for i in antécédent:
        if i+key>26 and i!=0:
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
               
    
    Affichage(code)

# Déchiffrement:
 
def Decodage(key_input,message_input):
    if key_input==None:
        key_input=int(input("Entrez la clé de déchiffrement: "))
        message_input=input("Entrez votre message à déchiffrer: ")
    words=[]
    for word in message_input:
        words.append(word)
        
    image=[]
    antécédent=[]
    for char in words:
        for keys,val in dic.items():
            if char==keys:
                image.append(val)
      
    # On va gérer la valeur de la clé au cas où elle est > à 26 ou négatif
    
    if key_input>26:
        key_input=key_input%26
    elif key_input<0 and key_input>-26:
        key_input=26+key_input # Ce n'est pas une "addition" key_input est négatif ici
    elif key_input<=-26:
        key_input=26-(-key_input%26) # Petite subtilité ici avec modulo pour comprendre: faut comparer print(-28%26) et print(28%26)
                                                  
    
    for i in image:
        if i-key_input<=0 and i!=0:
            antécédent.append(26+(i-key_input)) # Je mets 26 + et non 26 - car i-key_input est négatif
        elif i!=0:
            antécédent.append(i-key_input)
        else:
            antécédent.append(0)
            
    code=[]
    for v in antécédent:
        for key,val in dic.items():
            if val==v:
                code.append(key)
    Affichage(code)
 
    
def Attaque_cesar():
    message_input=input("Entrez votre message à déchiffrer: ")
    for i in range(1,27):
        Decodage(i,message_input)


while True:
    choix=int(input("----Bienvenu dans ce programme de Cryptographie----------\n Que voulez faire ?\n Chiffrer 1\n Dechiffrer 2\n Attaquer 3\n"))
    if choix==1:
        algo=int(input("Quel algorithme de chiffrement voulez vous utiliser ?\n Code_césar, le code de césar consiste à un décalage des lettres selon une clé donné, seulement 26 possibilités (Sécurité faible) 1\n\n Chiffrement par substitution, il existe un nombre de possibilités égale à 26!(factorielle) (Sécurité moyenne) 2\n\n Troisième 3 (Sécurité elevé)\n\n"))
        if algo==1:
            Codage()
    elif choix==2:
        algo=int(input("Quel algorithme de déchiffrement utiliser ?\n Déchiffrement d'un code césar 1\n Déchiffrement d'un code substitué 2\n Déchiffrement ... 3\n"))
        if algo==1:

            Decodage(key_input=None,message_input=None)
    elif choix==3:
        algo=int(input("Quel algorithme d'attaque utiliser ?\n Attaque force brute d'un code césar 1\n"))
        if algo==1:
            Attaque_cesar()
            
    restart=int(input("Voulez vous réessayer ?\nOui 1\nNon 2: "))
    if restart==1:
        pass
    else:
        break

    
    
    
    