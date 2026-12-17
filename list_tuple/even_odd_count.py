#count even and odd in a list
even = 0
odd = 0
li = list(map(int,input().split()))
for e in li:
    if e%2==0:
        even+=1
    else:
        odd+=1
print("Odd count:",odd)
print("Even count:",even)
