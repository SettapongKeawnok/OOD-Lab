def mod_position(arr, s):
    ans = []
    for i in range(s-1,len(arr),s):
        ans.append(arr[i])
    return ans

print("*** Mod Position ***")
text,num = input("Enter Input : ").split(",")
print(mod_position(text,int(num)))