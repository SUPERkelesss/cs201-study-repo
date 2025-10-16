#%%
def swap_count(arr, le, mid, ri):
    temp = [0] * (ri - le + 1)
    i,j,k = le, mid+1, 0
    count = 0
    while i<=mid and j <= ri:
        if arr[i] <= arr[j]:
            temp[k] = arr[i]
            i+=1
        else:
            temp[k] = arr[j]
            j+=1
            count += mid - i + 1
        k+=1
    
    while i<= mid:
        temp[k] = arr[i]
        i += 1
        k += 1
    
    while j<= ri:
        temp[k] = arr[j]
        j += 1
        k += 1

    for i in range(le,ri+1):
        arr[i] = temp[i-le]
    
    return count

def merge_sort(arr, le, ri):
    count = 0
    if le < ri:
        mid = (le + ri) // 2
        count += merge_sort(arr, le, mid)
        count += merge_sort(arr, mid+1, ri)
        count += swap_count(arr, le, mid, ri)
    return count

#%%

while True:
    n = int(input())
    if n == 0:
        break
    else:
        arr = []
        for _ in range(n):
            arr.append(int(input()))
        print(merge_sort(arr, 0, n-1))

