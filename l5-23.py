# -*- coding: utf-8 -*-
"""
Created on Wed Nov 25 20:06:02 2026

@author: mehregano
"""
i=3
while True:
    password=input("please enter password:")
    if password=="admin123":
        print("Access Granted")
        break
    else:
        i=i-1
        print(f"you can try only {i} times")
        if i==0:
            print("Account Locked")
            break
        
    
    
    
    
    
           
            