#showing highest aand lowest values of voltage sensor detected and also calculating average reading
voltage = (3.3, 3.1, 3.4, 2.9, 3.6, 3.0, 3.2)
count=0
highest=voltage[0]
lowest=voltage[0]
sum=0
count_values=0

for i in (voltage):
    count_values+=1
    if i > 3.2:

     count += 1
     
    if i > highest:
        highest=i
    if i< lowest:
        lowest=i


    sum = sum + i
    


print("Readings above 3.2:", count)
print("Highest:", highest)
print("Lowest:",lowest)
print("Sum:",sum)
print("Count:",count_values)


average=sum/count_values
print("average",average)
