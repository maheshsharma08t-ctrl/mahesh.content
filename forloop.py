n=100
for i in range(1,n+1):
  
  for j in range(1,n*2-i+1):
      print(" ",end=" ")
  
  for j in range(1,i+1):
      print("*",end=" ")
 
  print()
for x in range(1,n):
    for z in range(1,n+x+1):
      print(" ",end=" ")
    for z in range(1,n-x+1):
      print("*",end=" ")
    print()
