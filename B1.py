# generating the ohm's law table using fixed 10 ohm resistor and voltage from 1 to 10 Volts
Resistor=10
print("Value of R is =",Resistor)
V=1
for V in range(1,11):
    I=V/Resistor
    print("V=",V,"I=",I)
    V+=1
