n=int(input("enter the number"))
count=0
while(n>0):
 temp=n%10
 count+=1
 n=n//10
print("number of digits is : ",count)