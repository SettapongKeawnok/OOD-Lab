count = 0
def lucky_num(textnum):
    global count
    if len(textnum) == 1:
        textnum = int(textnum.pop())
        return print(f"Lucky Number: {textnum}")
    else:
        count += 1
        out_num = sum_text(textnum)
        if len(list(str(out_num))) != 1:
            print(f"Sum #{count} : {out_num}")
        return lucky_num(list(str(out_num)))

num = 0
def sum_text(text):
    global num
    if len(text) >= 1:
        num += int(text.pop())
        return sum_text(text)
    else:
        temp = num
        num = 0
        return temp

inp = int(input("Enter Input: "))
lucky_num(list(str(inp)))