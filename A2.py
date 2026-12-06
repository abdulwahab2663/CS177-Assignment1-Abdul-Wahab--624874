#Program to determine the direction of electric current (A to B, B to A, or no flow) 
# based on a user-provided current value.
current=float(input("Enter value of current:"))
if current >0:
    print("The current flow from A to B.")
elif current < 0:
    print("The current flow from B to A.")
elif current == 0:
    print(" No Current flows.")
