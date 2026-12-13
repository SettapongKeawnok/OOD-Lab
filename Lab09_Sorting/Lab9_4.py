def find_weight(world):
    weight = 0
    for i in world:
        weight += (ord(i) % ord('a')+1)
    return weight

def find_vowel(world):
    vowel = 0
    priority = "u"
    for i in world:
        if i in "aeiou":
            if i < priority:
                priority = i
            vowel+=1
    return (vowel,priority)

# def quickSort(l,type) :
#     qSort(l, 0, len(l)-1, type)

# def qSort(l, left, right, type):
#     if left < right:
#         p = partition(l, left, right, type)
#         qSort(l, left, p - 1, type)
#         qSort(l, p + 1, right, type)

# def partition(l, left, right, type):
#     if left == right:
#         if l[left] > l[right] :
#             l[left],l[right] = l[right],l[left]
#         return left
#     if type == "W":
#         pivot = find_weight(l[left])
#     elif type == "V":
#         pivot = find_vowel(l[left])
#     i, j = left, right
#     while i < j:
#         if type == "W":
#             while i < right and find_weight(l[i]) <= pivot:
#                 i += 1
#             while j > left and find_weight(l[j]) > pivot:
#                 j -= 1
#         elif type == "V":
#             while i < right and find_vowel(l[i]) <= pivot:
#                 i += 1
#             while j > left and find_vowel(l[j]) >= pivot:
#                 j -= 1
#         if i < j:
#             l[i], l[j] = l[j], l[i]
#     if left is not j:
#         l[left], l[j] = l[j], l[left]
#     return j

def bubblesort(l,type):
    st = []
    for last in range(len(l)-1, 0,-1):
        swaped = False
        for i in range(last):
            if type == "V":
                if find_vowel(l[i]) > find_vowel(l[i+1]):
                    l[i], l[i+1] = l[i+1], l[i]
                    swaped = True
            elif type == "W":
                if find_weight(l[i]) >= find_weight(l[i+1]):
                    l[i], l[i+1] = l[i+1], l[i]
                    swaped = True
        if not swaped:
            break
    return st

print("***Fun with Word***")
inp = input("Enter Input : ").split("/")
would_list = inp[0].split()
bubblesort(would_list,inp[1])
print(*would_list)