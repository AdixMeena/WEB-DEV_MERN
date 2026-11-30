x = [1,2,7,7,7,8,2,5,6,9,10]

high = max(x)
low = 1

k = 2
m = 3

def possible(self,arr,k,m,mid):
    count = 0
    nofb = 0
    for i in range(len(arr)):
        if(arr[i] >= mid):
            count += 1
        else:
            nofb += count//k
            count = 0
    nofb += count//k

    if nofb >= m:
        return True
    else:
        return False

while low <= high:
    mid = low+high//2

    if possible(x,k,m,mid):
        high = mid -1
    else:
        low = mid+1
        



    

