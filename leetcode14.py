# Longest Common Prefix
strs = ["ab", "a"]
st = ""

for i in range(len(strs[0])):
    flag = True

    for j in range(len(strs)):
        if len(strs[j]) <= i:
            flag = False
            break
        if strs[0][i] != strs[j][i] :
        
            flag = False
            break

    if flag == True:
        st += strs[0][i]
    else:
        break

print(st)