def bubblesort(l):
    swap_count = 0
    for last in range(len(l)-1, 0,-1):
        swaped = False
        for i in range(last):
            if l[i] > l[i+1]:
                l[i], l[i+1] = l[i+1], l[i]
                swap_count += 1
                print(f"Swap {swap_count}: ",end="")
                print(*l)
                swaped = True
        if not swaped:
            break
    return swap_count

def insertion(l):
    swap_count = 0
    for i in range(1,len(l)):
        insert = l[i]
        for j in range(i,-1,-1):
            if j > 0 and l[j-1] > insert:
                l[j] = l[j-1]
                swap_count += 1
                print(f"Swap {swap_count}: ",end="")
                print(*l)
            else:
                l[j] = insert
                break
    return swap_count

def selection(l):
    swap_count = 0
    for start in range(len(l)-1):
        smallest = l[start]
        smallest_i = start
        for i in range(start+1,len(l)):
            if l[i] < smallest:
                smallest = l[i]
                smallest_i = i
        if smallest_i != start: 
            l[start], l[smallest_i] = l[smallest_i], l[start]
            swap_count += 1
            print(f"Swap {swap_count}: ",end="")
            print(*l)
    return swap_count

print("*** Counted Sort ***")
inp = input("N, numbers, sort_choice: ").split(",")
st_list = []
for i in inp[1].split():
    st_list.append(int(i))

if inp[2] == '1':
    count = bubblesort(st_list)
elif inp[2] == '2':
    count = insertion(st_list)
elif inp[2] == '3':
    count = selection(st_list)

print("Final sorted array: ",end="")
print(*st_list)
print(f"Total swaps: {count}")