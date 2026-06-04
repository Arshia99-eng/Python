n=int(input("enter the number "))
temp=0
rev=""
while(n>0):
 temp=n%10
 rev=rev+str(temp)
 n=n//10
print("number after reversing is : ",rev)