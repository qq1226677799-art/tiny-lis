import sys,bisect as b
s=sys.stdin.read().split();p=1
for _ in range(int(s[0])):
 n=int(s[p]);p+=1;a=[]
 for x in map(int,s[p:p+n]):
  j=b.bisect_left(a,x);a[j:j+1]=[x]
 p+=n;print(len(a))
