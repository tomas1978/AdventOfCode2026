file = open("input.txt", "r")
id_list=[]

#Create array of rotations
for row in file:
    id_list.append(row.strip())

#Convert list to integer
for i in range(0,len(id_list)):
    id_list[i]=int(id_list[i])
id_list.sort()

#Find three most common values in list, remove all instances from them
#and put them in most_common_list
product=1
for i in range(0,3):
    most_common = max(set(id_list), key=id_list.count)
    print(most_common)
    while(most_common in id_list):
        id_list.remove(most_common)
    product*=most_common

print("Product of three most common IDs:",product)
