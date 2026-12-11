#!python3 
import os
os.system("cls")

Invalue=int(input("Please provide the number:"))
finalresult= "The provided number is the postive integer" if (Invalue >= 0) else "The provided number is the negative number" 

print("\n The final result :",finalresult,end="\n")

"""
If we missing else after the if statement we will get the error
   finalresult= "The provided number is the postive integer" if (Invalue >= 0)
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
SyntaxError: expected 'else' after 'if' expression
"""
