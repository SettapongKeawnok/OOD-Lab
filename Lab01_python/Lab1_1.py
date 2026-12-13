print("*** Converting hh.mm.ss to seconds ***")
h,m,s = input("Enter hh mm ss : ").split(" ")
h = int(h)
m = int(m)
s = int(s)
if (m >= 60 or m < 0):
    print("mm(",m,") is invalid!",sep="")
elif (h >= 24 or h < 0):
    print("hh(",h,") is invalid!",sep="")
elif(s >= 60 or s < 0):
    print("ss(",s,") is invalid!",sep="")
else:
    print(f"{h:02}:{m:02}:{s:02}",end=" = ")
    ans = h*60*60
    ans += m*60
    ans += s
    ans_dot = ans%1000
    ans = ans//1000
    if ans > 0:
        print(ans,ans_dot,sep=",",end=" ")
    else:
        print(ans_dot,sep=",",end=" ")
    print("seconds")