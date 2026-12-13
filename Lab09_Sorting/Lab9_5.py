def Combination(input_list, answer=None):
    if answer is None:
        answer = []

    if input_list == []:
        if answer:
            return [answer]
        else:
            return []
        
    with_first = Combination(input_list[1:],answer + [input_list[0]])

    with_out_first = Combination(input_list[1:],answer)
    return with_first + with_out_first


def list_num(text,out = []):
    if len(text) >= 1:
        num = int(text.pop(0))
        out.append(num)
        return list_num(text,out)
    else:
        return out
    
def clear_data(l,check):
    output = []
    for i in l:
        if sum(i) == check:
            output.append(i)
    return output

def quickSort(l) :
    qSort(l, 0, len(l)-1)

def qSort(l, left, right):
    if left < right:
        p = partition(l, left, right)
        qSort(l, left, p - 1)
        qSort(l, p + 1, right)

def partition(l, left, right):
    if left == right:
        if l[left] > l[right] :
            l[left],l[right] = l[right],l[left]
        return left
    pivot = l[left]
    i, j = left, right
    while i < j:
        while i < right and l[i] <= pivot:
            i += 1
        while j > left and l[j] >= pivot:
            j -= 1
        if i < j:
            l[i], l[j] = l[j], l[i]
    if left is not j:
        l[left], l[j] = l[j], l[left]
    return j

def bubblesort(l):
    st = []
    for last in range(len(l)-1, 0,-1):
        swaped = False
        for i in range(last):
            if len(l[i]) > len(l[i+1]):
                l[i], l[i+1] = l[i+1], l[i]
                swaped = True
        if not swaped:
            break
    return st
    
inp = input("Enter Input : ").split("/")
num_list = inp[1].split()
num = int(inp[0])
sort_list = list_num(num_list)
quickSort(sort_list)
all_com = Combination(sort_list)
output = clear_data(all_com,num)
for i in output:
    quickSort(i)
bubblesort(output)
if output == []:
    print("No Subset")
else:
    for i in output:
        print(i)