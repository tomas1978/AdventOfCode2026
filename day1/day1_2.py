file = open("input.txt", "r")
id_list=[]

#Create array of rotations
for row in file:
    id_list.append(row.strip())

#Convert list to integer
for i in range(0,len(id_list)):
    id_list[i]=int(id_list[i])
id_list.sort()

#Find three least common values in list, remove all instances from them
#and put them in least_common_list
product=1
for i in range(0,3):
    least_common = min(set(id_list), key=id_list.count)
    print(least_common)
    while(least_common in id_list):
        id_list.remove(least_common)
    product*=least_common

print("Product of three least common IDs:",product)
