# -*- coding: utf-8 -*-
"""
Created on Mon Mar 13 21:24:37 2023

@author: boyem
"""

def Bigrammes():
    with open("digrammes.txt","r",encoding="utf8") as f:
        f=f.readlines()
        f=[el.strip() for el in f]
        f=" ".join(f)
        f=f.split("\t")
        
    bigrammes={}
    for el in f:
        el=el.split(" ")
        if len(el)==3:
            bigrammes[el[0]]=el[1]
        elif len(el)==5:
            bigrammes[el[0]]=el[1]
            bigrammes[el[2]]=el[3]
            
    return bigrammes
        
  
    
