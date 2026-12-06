#getting iinput and calculating current and power 
def current(r1,r2):
    divide=r1/r2
    return divide
def power(n1,n2):
    multiply=n1**2*n2
    return multiply

voltage=int(input("Enter voltage:"))
resistance=int(input("Enter resiitance:"))
I=current(voltage,resistance)
P=power(I,resistance)

print("current",I)
print("power",P)
