# Q2. Give a I/P String :- Python is very Simple
#     O/p :- nohtyP si yrev elpmiS

s="Python is very Simple"

words=s.split()
li=[]
for i in words:
    li.append(i[::-1])
result = " ".join(li)
print(result)
