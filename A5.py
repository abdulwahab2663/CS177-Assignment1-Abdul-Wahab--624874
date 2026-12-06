R1=int(input("Enter R1:"))
R2=int(input("Enter R2:"))
R3=int(input("Enter R3:"))
if R1 >R2>R3:
    print("LARGEST",R1,"Ohm\nSMALLEST=",R3,"Ohm")
elif R1>R3>R2:
    print("LARGEST=",R1,"Ohm\nSMALLEST=",R2,"Ohm")
if R2>R1>R3:
    print("LARGEST=",R2,"Ohm\nSMALLEST=",R3,"Ohm")
elif R2>R3>R1:
    print(" LARGEST= ",R2,"Ohm\nSMALLEST=",R1,"Ohm" )
if R3>R1>R2:
    print("LARGEST=",R3, "Ohm\nSMALLEST=" ,R2,"Ohm")
elif R3>R2>R1:
    print("LARGEST=", R3,"Ohm\nSMALLEST=",R1,"Ohm")
