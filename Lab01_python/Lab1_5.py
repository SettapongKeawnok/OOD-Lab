bid = [int(x) for x in input("Enter All Bid : ").split(" ")]
bid.sort()
if len(bid) < 2:
    print("not enough bidder")
else:
    if bid[-1] == bid[-2]:
        print("error : have more than one highest bid")
    else:
        for i in range(0,len(bid)):
            if bid[i] < bid[-1]:
                continue
            else:
                print(f"winner bid is {bid[-1]} need to pay {bid[i-1]}")