# -*- coding: utf-8 -*-
"""
Created on Thu Nov 19 15:05:20 2026

@author: mehregano
"""

students = [
 ("Ali", 22, 18),
 ("Sara", 20, 15),
 ("Reza", 23, 9),
 ("Mina", 21, 20),
 ("Nima", 19, 12),
 ("Amir", 24, 7)
]


for item in students:
    print(f"Name:{item[0]},Age:{item[1]},score:{item[2]}")
   
    
# =============================================================================
#    
# =============================================================================

students = [
 ("Ali", 22, 18),
 ("Sara", 20, 15),
 ("Reza", 23, 9),
 ("Mina", 21, 20),
 ("Nima", 19, 12),
 ("Amir", 24, 7)
]

low=[]
for item in students:
    if item[2]<=10:
        low.append(item[0])
        
print(low)  

# =============================================================================
# =============================================================================

students = [
 ("Ali", 22, 18),
 ("Sara", 20, 15),
 ("Reza", 23, 9),
 ("Mina", 21, 20),
 ("Nima", 19, 12),
 ("Amir", 24, 7)
]

Top=[]

sum1=0

for item in students:
    sum1=sum1+item[2]
    
average=sum1/len(students)
print(f" class Average for {len(students)} student is {average}")

for item in students:
    if item[2]>average:
        Top.append(item[0])
        
print(Top)        
    
    

# =============================================================================
# =============================================================================

students = [
 ("Ali", 22, 18),
 ("Sara", 20, 15),
 ("Reza", 23, 9),
 ("Mina", 21, 20),
 ("Nima", 19, 12),
 ("Amir", 24, 7)
]

for item in students:
    if item[2]==20:
        print(f"Max score is belong to {item[0]}")



    