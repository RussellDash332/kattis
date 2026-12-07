D=[0]+[1e9]*255
for j in range(len(s:=[*map(int,input())])):
 E=[1e9]*256
 for k in range(256):
  for c in(0,1):E[u]=min(E[u:=(k<<1|c)&255],D[k]+sum((j<i+s[i]<j+s[j])*((k>>~i+j)%2==c)for i in range(max(0,j-8),j)))
 D=E
print(min(D))