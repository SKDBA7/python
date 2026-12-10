#!python3
import os
os.system("cls")

Invalue01 = int(input("Please provide the value for the frist number:"))
Invalue02 = int(input("Please provide the value for the second number:"))

Highest=Invalue01 if Invalue01 > Invalue02 else Invalue02
print("The Highest Number for the give value :",Highest,end="\n")
