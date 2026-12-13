inp = input("Enter : ").split(",")

count_list = []

for i in inp:
    for j in i:
        if j not in count_list and j != " ":
            count_list.append(j)

count_list.sort()