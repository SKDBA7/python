#! python3
import sys
import os 
os.system("cls")

Invalue = int(input("\n Please Enter any numerical value:"))
print("\n The given value from the enduser:",Invalue,end="\n")

if (Invalue == 0) : 
	print("\n Zero cannot be Determined whether the even or Odd Number...Terminating the Proccess..",end="\n")
	sys.exit()

if (Invalue == 1) : 
	print("\n One cannot Be Determined whether the even or Odd Number...Terminating the Proccess..",end="\n")
	sys.exit()


finalresult="The Given value is an Even number" if ((Invalue%2)== 0) else "The Given value is an odd nummber"
print(finalresult,end="\n")


print("Currently we are out of the if branch We are current in main Stream branch",end="\n")