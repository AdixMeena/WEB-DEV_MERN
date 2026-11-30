x  = int(input("give me a number:  "))

low , high = 1 , x
ans = 0
while low <= high:
    mid = (low+high)//2

    if mid*mid <= x:
        ans = mid
        low = mid +1
    else:        
        high = mid - 1
    
print(ans)


# x  = int(input("give me a number:  "))

# low , high = 1 , x
# ans = 0
# while low <= high:
#     mid = (low+high)//2

#     if mid*mid <= x:
#         ans = mid
#     elif mid*mid > x:
#         high = mid - 1
#     else:
#         low = mid +1
# print(ans)