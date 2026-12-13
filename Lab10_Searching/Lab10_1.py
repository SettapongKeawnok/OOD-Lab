inp = input("Enter Input : ").split("/")
number = inp[0].split()
find_num = float(inp[1])

data = [float(x) for x in number]

def binary_search(l,num):
    low = 0
    high = len(l)-1
    mid = 0
    while low <= high:
        mid = int((low + high)/2)
        if l[mid] < num:
            low = mid + 1
        elif l[mid] > num:
            high = mid - 1
        else:
            low = high + 1
    if num == l[mid]:
        return mid
    else:
        if low > len(l)-1:
            return 999
        elif high < 0:
            return -1
        else:
            index = (low + high) /2
            return index
    
index = binary_search(data,find_num)
if index > len(data)-1:
    percentile = 100
elif index == -1:
    percentile = 0
else:
    index = float(index)
    index = round(index, 2)
    percentile = ((index + 1) * 100) / (len(data))
    if percentile == 100:
        percentile = int (percentile)
print()
print(f"index      :   {index}")
print(f"percentile :   {percentile}")