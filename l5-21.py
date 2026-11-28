# -*- coding: utf-8 -*-
"""
Created on Wed Nov 25 13:03:52 2026

@author: mehregano
"""

sum1=0

num=int(input("please enter num:"))

while num!=0:
    sum1=sum1+num
    num=int(input("please enter num:"))
    

print(sum1) 

##################################################


sum1=0

while True:
    num=int(input("please enter num:"))
    if num==0:
       print(sum1)
       break