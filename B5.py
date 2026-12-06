#using if else conditional statement to group the 1% and 5% tolerance of 100 ohm resistor.
one_per =0
five_per=0
unusable_resistor=0

while True:
 resistor_value=float(input("Enter value of resistor"))
 
 if resistor_value == 0:
    break


 if resistor_value >= 99  and resistor_value <=101:
    one_per +=1
 elif resistor_value >=95 and resistor_value <= 105:
    five_per +=1
 elif resistor_value <95 or resistor_value >105:
    unusable_resistor+=1


print("1% tolerance (99.0 to 101.0 ohms)",one_per)
print("5% tolerance (95.0 to 105.0 ohms, excluding those that qualify for 1%) ",five_per)
print("rejected outside 95 to 105 ohms",unusable_resistor)  
