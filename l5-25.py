# -*- coding: utf-8 -*-
"""
Created on Wed Nov 25 20:54:15 2026

@author: mehregano
"""

print("====UserManagment====")

print("1-Add user"
" 2-Show user"
" 3-Search user"
" 4-Exit") 
print("**************************") 
 
choice=input("enter your choice :")          
users=[]
while True:
    if choice=="1":
        name=input("please enter user name:")
        users.append(name)
        print("1-Add user"
        " 2-Show user"
        " 3-Search user"
        " 4-Exit")   
        print("**************************") 
        choice=input("enter your choice :")  
        
        
    elif choice=="2": 
        print(users)
        print("1-Add user"
        " 2-Show user"
        " 3-Search user"
        " 4-Exit") 
        print("**************************") 
        choice=input("enter your choice :")  
        
        
    elif choice=="3":
        sname=input("enter name:")
        count=users.count(sname)
        
        if count>=1:
            print("the name is in the list")
        else:
            print("the name isn't in the list")
        print("1-Add user"
        " 2-Show user"
        " 3-Search user"
        " 4-Exit") 
        print("**************************") 
        choice=input("enter your choice :") 
        
        
    elif choice=="4":
        break
         
     
            
            
        
                              
            
        

         
        
        
    
