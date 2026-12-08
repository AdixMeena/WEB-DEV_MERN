x = [1,1,2,2,3,4,4,5,5,6,6]
 low = 1
 high = len(x)-1

 while low <= high:
    mid = (low+high)//2
    if x[mid] != x[mid-1] and x[mid] != x[mid+1]:
        print("found it")
        break
    elif mid % 2 == 0 and mid[x] == mid[x+1]:

