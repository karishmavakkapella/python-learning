#remove duplicates 1 2 3 2 5 2   1 2 3 5
li = list(map(int,input().split()))
n=[]
for e in li:
    if e not in n:
        n.append(e)
print(n)        
