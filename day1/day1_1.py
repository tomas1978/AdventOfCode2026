file = open("input_small.txt", "r")
id_list=[]
most_common=[]

#Create array of rotations
for row in file:
    id_list.append(row.strip())

id_list.sort()

print (id_list)

instance_start=0
value=id_list[instance_start]
instances=id_list.count(value)
most_common.append(value)

print(most_common)

#instance_start+=int(value)
#value=id_list[instance_start]
#instances=id_list.count(value)



#for i in range(0,len(id_list)):
#    value=
