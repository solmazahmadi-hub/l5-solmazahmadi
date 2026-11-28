# -*- coding: utf-8 -*-
"""
Created on Wed Nov 25 19:57:29 2026

@author: mehregano
"""

password="python123"

passuser=input("please enter password:")

while passuser!=password:
    passuser=input("please enter password:")
    
print("login successful")    
    
################################################

while True:
    passuser=input("please enter password:")
    if passuser=="python123":
        print("login successful") 
        break
    