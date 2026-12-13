def sort_item(data):
    print("----------------------------------------")
    print("Sort by price :")
    #YOUR CODE HERE
    quickSort(data,0)
    print_items(data)
    
    print("----------------------------------------")
    print("Sort by price and alphabet :")
    #YOUR CODE HERE
    quickSort(data,1)
    print_items(data)

def quickSort(l,type_sort) :
    qSort(l, 0, len(l)-1,type_sort)

def qSort(l, left, right,type_sort):
    if left < right :
        p = partition(l, left, right,type_sort)
        qSort(l, left, p - 1,type_sort)
        qSort(l, p + 1, right,type_sort)

def partition(l, left, right,type_sort):
    if left == right: #
        if l[left] > l[right] :
            l[left],l[right] = l[right],l[left]
        return left
    if type_sort == 1:
        pivot = (l[left][1], l[left][0])
    else:
        pivot = l[left][1]
    i, j = left, right #
    while i < j:
        if type_sort == 1:
            while i < right and (l[i][1],l[i][0]) <= pivot:
                i += 1
            while j > left and (l[j][1],l[j][0]) >= pivot:
                j -= 1
        else:
            while i < right and l[i][1] <= pivot:
                i += 1
            while j > left and l[j][1] >= pivot:
                j -= 1
        if i < j:
            l[i], l[j] = l[j], l[i]
    if left is not j:
        l[left], l[j] = l[j], l[left]
    return j

def print_items(data):
    for i, (name, price) in enumerate(data):
        print(f"{i+1:>2}. {name:<12}{price:>4}")


inp = (input("Enter Input : ")).split(",")

data = [(name, int(price)) for item in inp for name, price in [item.split()]]

sort_item(data)