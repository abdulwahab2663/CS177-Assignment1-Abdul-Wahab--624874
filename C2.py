# getting input three resistances and calculating equivalent parallel resistance
def resistance_in_parallel(r1,r2,r3):
     deniminator=(r1*r2)+(r2*r3)+(r3*r1)
     numerator=r1*r2*r3

     result= numerator/deniminator
     return result
resis1=int(input("enter a resistance:"))
resis2=int(input("enter a resistance:"))
resis3=int(input("enter a resistance:"))
 
r_eq=resistance_in_parallel(resis1,resis2,resis3)

print(r_eq)
