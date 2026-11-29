x = [1,2,3,4,5,6,7,8,5,1]

low ,high = 0 , len(x)-1

while low <= high:
    mid = (low+high)//2
    
    if x[mid-1] < x[mid] > x[mid+1]:
        print("found", x[mid])
        break
    elif x[mid] > x[low]:
        low = mid +1
    else:
        high = mid -1
