#A1.  Fuse Check (Ohm's Law)   [5 marks] 
#Take the voltage V (in volts) and resistance R (in ohms) from the user and calculate the current 
#I = V / R. If the current is more than 2 A, print "Fuse will blow"; otherwise print "Circuit is safe". 
#If R  zero or negative, print the  Invalid resistance instead. 
voltage=float(input("Enter a voltage value :"))
resistance=float(input("Enter a resistance value :"))
if resistance <=0:
  print("invalid resistance value.")
elif resistance > 0 :
    current=voltage/resistance
    print("Value of current:",current)
    if current <= 2:
      print("The circuit is safe.")
    elif current>=2:
      print("The circuit blow as current value exceed 2A.")
