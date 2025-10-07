
def binary(s,e,li,se):
    
    if i in li:
        mid=(s+e)//2
        if li[mid]==se:
            return mid
        elif li[mid]>se:
            return binary(s,mid,li,se)
        else:
            return binary(mid+1,e,li,se)
    else:
        return -1
a=int(input("enter  the element"))
li=[]

for i in range(a):
    li.append(int(input("num")))
li.sort()    
se=int(input("ener sesrch "))
print(binary(0,a-1,li,se))




n=int(input("no"))
k=n-1
for i in range(0,n):
      for j in range (0,k) :
            print(end=" ")
      k=k-1
      for j in range(0,i+1):
            print("*",end=" ")
      print("\r")
      
      
      
      






        
        
        
            
    
