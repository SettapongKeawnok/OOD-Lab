inp = input("Enter : ").split(",")

count_list = []

for i in inp:
    for j in i:
        if j not in count_list and j != " ":
            count_list.append(j)

count_list.sort()

print("    ",end="")
print(*count_list,sep="  ")

for row in count_list:
    count = 0
    print(f"{row} : ",end="")
    for colum in count_list:
        count +=1
        print_c = 0
        for item in inp:
            if count != len(count_list):
                if item[0] == row and item[2] == colum:
                    print("1,",end=" ")
                    print_c += 1
                    break
            else:
                if item[0] == row and item[2] == colum:
                    print("1")
                    print_c += 1
                    break
        if print_c == 0:
            if count != len(count_list):
                print("0,",end=" ")
            else:
                print("0")
        