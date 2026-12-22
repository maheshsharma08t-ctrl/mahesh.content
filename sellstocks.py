prices=[7,1,5,3,6,4]
min=prices[0]
max=0
for i in range(len(prices)-1):
             if(prices[i]<min):
                min=prices[i]
for j in range(min,len(prices)):
     if(prices[j]>max):
        max=prices[j]
    
profit=max-min

print(profit)