A=int(input("Enter A in bit 1 or 0:"))
B=int(input("Enter B in bit 1 or 0:"))

if(A==0 or A==1) and (B==0 or B==1):

   AND=A*B 
   if AND == 1:
    print("AND=1 ")
   else:
     print("AND=0")
   OR=A+B

   if OR >= 1:
    print("OR=1")
   else :
    print("OR=0")
   if OR == 1:
    print("XOR=1")
   else:    
    print ("XOR=0")
else:
 print('Invalid bits')
