# -*- coding: utf-8 -*-
"""
Created on Wed Nov 18 12:15:35 2026

@author: mehregano
"""

users = [
 (1, "ali", "active"),
 (2, "sara", "inactive"),
 (3, "reza", "active"),
 (4, "mina", "inactive"),
 (5, "nima", "active")
]

state="a"

username=input("insert username:")

for item in users:
    if item[1]==username:
        print(f"ID={item[0]},status={item[2]}")
        break
    else:
        state="b"
 
if state=="b":
    print("user is not valid")
        