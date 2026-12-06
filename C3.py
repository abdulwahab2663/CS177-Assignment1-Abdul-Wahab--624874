# converting a decimal number into binary digits
def decimal_number(n):
    if n==0:
      return "0"
    binary_num=[]
    while n > 0:
        remainder=n%2
        binary_num.append(str(remainder))
        n=n//2
    return"".join(reversed(binary_num))
print(decimal_number(10))
print(decimal_number(1000))
