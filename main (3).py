n=int(input("enter the number:"))
out=0
while n>0:
    rem=n%10
    out=out+rem
    n=n//10
print(out)    
    