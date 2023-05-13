# -*- coding: utf-8 -*-
"""
Created on Thu May 11 22:24:27 2023

@author: boyem
"""

import random
import time
key=["e","d","s","f"]

input("Tapez les lettres correspondantes le plus rapidement possible.")

score=0
start_time=time.monotonic()

current_time=time.monotonic()

time_passed=current_time-start_time


while time_passed<30:
    value=random.choice(key)
    player=input(f"Ecrivez {value}: ")
    if player==value:
        print("Correct")
        score+=1
    else:
        print("Faux")
        score-=1
    
    current_time=time.monotonic()

    time_passed=current_time-start_time

    
print("Vous avez obtenu un score de: ",score)
    
    
    
    
