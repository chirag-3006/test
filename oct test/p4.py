list1=[10, 20, 30, 40, 50]
list2= [30, 40, 60, 70]

common=[]
unique=[]

for i in list1:
    if i in list2:
        common.append(i)
    else:
        unique.append(i)

for i in list2:
    if i not in list1:
        unique.append(i)

print("Common elemants:", common)
print("Unique elemmnts:", unique)