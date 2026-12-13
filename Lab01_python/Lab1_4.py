print("*** Fun with Drawing ***")
num = int(input("Enter input : "))
# บนหัวใจ
for j in range(1,num+1):
    for i in range(0,num-j):
        print(".",end="")
    print("*",end="")
    # +
    if (j-1)*2-1 > 0:
        for i in range((j-1)*2-1):
            print("+",end="")
        print("*",end="")
    # .
    for i in range(1,(num-j)*2):
        print(".",end="")
    if j != num:
        print("*",end="")
    # +
    if (j-1)*2-1 > 0:
        for i in range((j-1)*2-1):
            print("+",end="")
        print("*",end="")
    # .
    for i in range(0,num-j):
        print(".",end="")
    print("")
# ด้านล่าง
for k in range(1,(num*4-4)//2+1):
    for i in range(k):
        print(".",end="")
    print("*",end="")
    # 3 เหลี่ยมล่าง
    for j in range(1,(num*4-4)-k*2):
        print("+",end="")
    if k != (num*2)-2:
        print("*",end="")
    for i in range(k):
            print(".",end="")
    print("")


# *** Fun with Drawing ***
# Enter input : 5
# ....*.......*....
# ...*+*.....*+*...
# ..*+++*...*+++*..
# .*+++++*.*+++++*.
# *+++++++*+++++++*
# .*+++++++++++++*.
# ..*+++++++++++*..
# ...*+++++++++*...
# ....*+++++++*....
# .....*+++++*.....
# ......*+++*......
# .......*+*.......
# ........*........