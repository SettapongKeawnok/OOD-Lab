
def bubblesort(list,count):
    if count == 0:
        return list
    
    def swap(range_sw,round = 0):
        if round >= range_sw:
            return
        if list[round] > list[round+1]:
            list[round], list[round+1] = list[round+1], list[round]
        round += 1
        swap(range_sw,round)

    swap(count)
    count -= 1
    bubblesort(list,count)

inp = input("Enter Input : ").split()
st_list = []
for i in inp:
    st_list.append(int(i))
bubblesort(st_list,len(st_list)-1)
print(st_list)