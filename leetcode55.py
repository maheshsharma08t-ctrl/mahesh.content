#Length of Last Word
s="luffy is still joyboy  "
count=0
for i in range(len(s)-1,0,-1):
       
            if(count==0 and s[i]==" "):
                continue
            elif(count>=1 and s[i]==" "):
                break
            else:
                count+=1
print(count)