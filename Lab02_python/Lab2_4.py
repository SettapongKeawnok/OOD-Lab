num = [int(x) for x in input("Enter Your List : ").split(" ")]
check = []
ans = []
if len(num) < 3:
    print("Array Input Length Must More Than 2")
else:
    for i in range(0,len(num)):
        for j in range(i+1,len(num)):
            for k in range(j+1,len(num)):
                check.append(num[i])
                check.append(num[j])
                check.append(num[k])
                if sum(check) == 0:
                    check.sort()
                    if check not in ans:
                        ans.append(check)
                check = []
    print(ans)