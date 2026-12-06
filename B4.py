#checking the streak of voltage  of 2 interval and then counting the drop and print the period with more fall
voltages=(12.6,12.5,12.5,12.3,12.1,11.9,12.0,11.8,11.6,11.5,11.2)
count=0
count_value=0
highest_value_first=voltages[0]
smallest_value_first=voltages[0]
highest_for_second=voltages[6]
lowest_for_second=voltages[6]

for i in  (voltages[0:6]):

    
    count+=1


    if i > highest_value_first:

        highest_value_first=i

    if i < smallest_value_first:
       smallest_value_first=i

for j in (voltages[6:12]):
    count_value+=1

    if j > highest_for_second:
      highest_for_second=j

    if j < lowest_for_second:
        lowest_for_second=j
        
if count > count_value:
    print("starting voltage",highest_value_first,"V")
    print("ending voltage",smallest_value_first,"V")
    print("longest continous drop",count)
elif count < count_value:
    print("starting for second cycle",highest_for_second,"V")
    print("ending for second cycle",lowest_for_second,"V")
    print("continous drop for second",count_value)
    
