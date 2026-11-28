# -*- coding: utf-8 -*-
"""
Created on Wed Nov 25 20:40:35 2026

@author: mehregano
"""

secret_number=13

num=int(input("please enter number:"))
while num !=secret_number:
    if num<secret_number:
        print("Too low")
        num=int(input("please enter number:"))
    else:
        print("Too high")
        num=int(input("please enter number:"))
        
print("correct!")        
     
                  
 ###################################################

secret_number=13
while True:
    num=int(input("please enter number:"))
    if num==13:
        print("correct")
        break
    else:
        if num>13:
            print("too high")
        else:
            print("too low")
        
         
        
         
        