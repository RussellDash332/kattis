n,a,k=map(int,input().split())
if n>a:print(~-k//a+1);exit()
l=1;z=n+~-k//a+1;f=lambda t:n-t+~-k//(a%t)+1if t and a%t else z
while l<=n:
 q=a//l;r=min(n,a//q);t=(a-(k*q)**.5)/q;u=int(t);v=u+1
 if(u<r)*(v>l):z=min(z,f(u),f(v))
 else:z=min(z,f(l),f(r))
 l=r+1
print(z)