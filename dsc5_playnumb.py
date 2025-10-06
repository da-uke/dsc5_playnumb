pal=int(input("ENTER NUMBER"))
on=pal
rn=0
while pal>0:
    dig=pal%10
    rn=rn*10+dig
    pal=pal//10
if rn==on:
    print("PALINDROME!")
else:
    print("😭")
    
n1=int(input("ENTER A NUMBER"))
n2=int(input("ENTER A NUMBER"))
if n1>n2:
    b=n1
    s=n2
else:
    b=n2
    s=n1
while s>0:
    m=s
    s=b%s
    b=m
print(m)
