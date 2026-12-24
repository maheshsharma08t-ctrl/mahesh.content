# Longest Substring Without Repeating Characters
s = "abcabcbb"
count=0
t=[]
for i in range(len(s)-1):
       for j in range(i+1,len(s)):
                    if(s[i]==s[j]):
                        if s[i] not in t:
                            t.append(s[i])
                            count+=1
                            break
                        else:
                             
                             pass
                            
                            
                   
                        
print(s)                
print(count)