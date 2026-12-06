#summing up the resistors values connected in sereies
number=int(input("how many resistors:"))
sum=0
for i in range(1,number+1):
 resistor=int(input(f"Enter R{i}: "))
 i+=1
 sum+=resistor

print("Total resistance ",sum)
 
