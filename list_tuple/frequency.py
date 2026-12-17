#find frequency of each element of a list
li = list(map(int,input().split()))
d=[]
for e in li:
    if e not in d:
        print(f"count of {e}:{li.count(e)}")
        d.append(e)
