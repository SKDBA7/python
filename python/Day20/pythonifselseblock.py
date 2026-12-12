#!python3
import os
os.system("cls")

Invalue01=float(input("Please provide the mark by the student:"))
print("\n Please wait we are processing your request...",end="\n")

if Invalue01 < 0 : 
 print("\n The given number is not a positive number, Provide a valid number")
else : 
 if Invalue01 >= 90 : 
    outvalue = "A"
 else : 
  if Invalue01 >= 80 : 
    outvalue = "B"
  else : 
   if Invalue01 >= 70 : 
        outvalue = "C"
   else : 
        outvalue = "D"
 print("\n He has secured the Grade :", outvalue,end="\n")

 
""" 


Print("\n He has secured the Grade :", outvalue,end="\n")
Main error I fought is space in this method we have to be very carefully using the space after if and else block if not we will error like space  

"""
