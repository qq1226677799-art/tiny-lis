import os,bisect as b
i=os.listdir('/input')[0]
s=open('/input/'+i).read().split()
p=1;o=[]
for _ in range(int(s[0])):
 n=int(s[p]);p+=1;a=[]
 for x in map(int,s[p:p+n]):
  j=b.bisect_left(a,x);a[j:j+1]=[x]
 p+=n;o.append(str(len(a)))
open('/output/'+i[:-3]+'.out','w').write('\n'.join(o)+'\n')
