def star_to_delta(ra,rb,rc):
    numerator=(ra*rb)+(ra*rc)+(rb*rc)
    rab=numerator/rc
    rbc=numerator/ra
    rca=numerator/rb

    return round(rab, 2),round(rbc, 2),round(rca, 2)

r1=int(input("R1:"))
r2=int(input("R2:"))
r3=int(input("R3:"))

print(star_to_delta(r1,r2,r3))
