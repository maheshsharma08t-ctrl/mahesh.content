#Number of Employees Who Met the Target
hours = [0,1,2,3,4]
target = 2
x=[]
for i in range(len(hours)):
            if(hours[i]>=target):
                x.append(i)
print(len(x))