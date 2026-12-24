s= [4,3,2,7,8,2,3,1]
s.sort()
#[1, 2, 2, 3, 3, 4, 7, 8]
mt=[]
for i in range(len(s)-1):
     for j in range(i+1,len(s)):
          if(s[j]-s[i]==1 ):
               continue
          else:
               #k=(s[i]+1)
               #mt.append(k)
               print(s[i])
#print(mt)