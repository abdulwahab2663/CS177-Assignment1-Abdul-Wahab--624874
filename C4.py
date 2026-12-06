def load_divider(vs,r1,r2,rl):
   
   vs_r1=vs*(r2/r1+r2)
   rl_parallel=(r2*r1)/(r2+rl)
   vs_loaded=vs*(rl_parallel/(r1*rl_parallel))
   return vs_loaded,vs_r1

voltage_supplied=float(input("VOLTAGE SUPPLIED"))
resistor_1=float(input("R1 :"))
resistor_2=float(input("R2"))
resistor_load=float(input("R_LOAD"))

print(load_divider(voltage_supplied,resistor_1,resistor_2,resistor_load))
