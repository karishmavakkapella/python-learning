#create a list and print it
li = list(map(int,input().split()))
for e in li :
    print(e)
#indexing
print("first:",li[0])
print("second:",li[1])
print("last:",li[-1])
print("Second last:",li[-2])
#sum
print("sum:",sum(li))
sum=0
for e in li:
    sum+=e
print("sum:",sum)
#changing list elements
li[2]=200
li[4]=400
print(li)
