A,Q,*V=map(int,open(0).read().split());M=10**9+7;R={}
for v in V:
 c=v;print(r:=(pow(2,A-v.bit_length(),M)-R.get(v,0))%M)
 while c:R[c]=R.get(c:=(c-pow(2,c.bit_length()-1,M))%M,0)+r