upperlimit=int(input("enter the maximum number: "))
lowerlimit=int(input("enter the minimum number: "))
for i in range(lowerlimit,upperlimit+1):
    for j in range(2,i):
     if i%j==0:
        break
    else:
       print(i)