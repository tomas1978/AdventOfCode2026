file = open("input_small.txt", "r")
id_list=[]
most_common=[]

#Create array of rotations
for row in file:
    id_list.append(row.strip())

for i in range(0,len(id_list)):
    id_list[i]=int(id_list[i])
id_list.sort()

print (id_list)

instance_start=0
value=id_list[instance_start]

instances=id_list.count(value)
most_common.append(value)

print(most_common)

instance_start+=id_list.count(value)
value=id_list[instance_start]
most_common.append(value)
print(most_common)
#instances=id_list.count(int(value))



#for i in range(0,len(id_list)):
#    value=
