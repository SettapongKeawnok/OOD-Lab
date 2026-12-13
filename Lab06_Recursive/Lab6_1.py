min = 1000
def find_min(num):
    len(num)
    if len(num):
        temp = int(num.pop())
        global min
        if temp < min:
            min = temp
        return find_min(num)
    else:
        return min

inp = input("Enter Input : ").split(' ')
print(f"Min : {find_min(inp)}")