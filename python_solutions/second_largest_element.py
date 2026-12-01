#a=[3,7,9,5,8]
#result=5
def KthLargestelement(a,k):
 s=sorted(a)
 return(s[-k])
a=list(map(int,input().split()))
k=int(input())
print(KthLargestelement(a,k))