print("This is your BOOK!!!")
inp = input("Enter input: ").split("/")
book = inp[0].split()
find = inp[1].split()

fee = 0

data = [x for x in book]
customer = [f for f in find]
counter = []

def find_it(data ,book, price):
    global counter
    if book in counter and book not in data:
        data.insert(0,book)
        print(f"Search {book} -> add new book ->  ",end="")
        print(*data)
        price += 1
        return price
    for i in range(len(data)):
        if data[i] == book:
            data.insert(0,data.pop(i))
            print(f"Search {book} -> found at {i+1} move to front ->  ",end="")
            print(*data)
            price += (i+1)
            return price
    print(f"Search {book} -> not found -> ",end="")
    print(*data)
    counter.append(book)
    return 0

for i in customer:
    out = find_it(data,i,fee)
    if out != 0:
        fee = out
    else:
        fee += len(data)+1

print()
print("Final books: ",end="")
print(*data)
print(f"Total cost: {fee}")