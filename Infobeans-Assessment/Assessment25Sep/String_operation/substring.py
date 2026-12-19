
def substring(s):
 
 for i in range(len(s)):
    for j in range(i,len(s)+1):
        sub=s[i:j]
        print(sub)
