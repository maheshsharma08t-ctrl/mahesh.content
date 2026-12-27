num=8

while(num>9):
    sum=0
    while(num>0):
        temp=num%10
        sum+=temp
        num//=10

    num=sum
print(num)
