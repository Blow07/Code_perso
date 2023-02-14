# -*- coding: utf-8 -*-
"""
Created on Sun Feb 12 16:12:49 2023

@author: boyem
"""

#CHIFFREMENT:

import random
secret=["!","§","%","$","µ","¤","?"]
code=(input("Entrez votre code à chiffrer: "))
code_list=(list(code))
for indice in range(0,len(code_list)):
    n=random.randrange(0, (len(secret)-1))
    code_list[indice]=secret[n]
print(f"Votre mot de passe chiffré devient {code_list}")