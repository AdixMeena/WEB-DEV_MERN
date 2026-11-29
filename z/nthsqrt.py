x = int(input("GIVEMMME a number: "))
y = int(input("GIVEMMME a power: "))

low , high = 0 , x
ans = -1

while low <= high:
    mid= (low+high)//2

    if mid ** y == x:
        ans = mid
        low = mid+1
    else:
        high = mid -1



print(ans)

