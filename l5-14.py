# -*- coding: utf-8 -*-
"""
Created on Wed Nov 18 11:50:34 2026

@author: mehregano
"""

products = [
 ("Laptop", 50000, 2),
 ("Mouse", 800, 3),
 ("Keyboard", 1500, 2),
 ("Monitor", 12000, 1)
]

sum1=0

for item in products:
    price=item[1]*item[2]
    print(f"price is {price}")
    sum1=sum1+price
    
print(f"final price is :{sum1}")    