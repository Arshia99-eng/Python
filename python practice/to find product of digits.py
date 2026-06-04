n=int(input("enter the number "))
p=1
while(n>0):
    temp=n%10
    p=p*temp
    n=n//10
print("the product of the digits is : ",p)