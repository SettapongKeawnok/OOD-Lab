class Data:
    def __init__(self, key, value):
        self.key = key
        self.value = value

    def __str__(self):
        return "({0}, {1})".format(self.key, self.value)


class HashTable:
    def __init__(self, size, maxCollision):
        self.size = int(size)
        self.maxCollision = int(maxCollision)
        self.table = self.create_table()
        self.is_full = False
        self.full_msg_shown = False

    def create_table(self):
        return [None] * self.size

    def hashing(self, key_sum, probe):
        return (key_sum + pow(probe, 2)) % self.size

    def check_full(self):
        return all(self.table)

    def add_to_table(self, data, probe=0):
        key_sum = calculate_key(data.key)

        # if self.check_full():
        #     print("This table is full !!!!!!")
        #     return

        if probe == self.maxCollision:
            print("Max of collisionChain")
            return

        index = self.hashing(key_sum, probe)
        if self.table[index] is None:
            self.table[index] = data
        else:
            print(f"collision number {probe+1} at {index}")
            self.add_to_table(data, probe+1)

    def show_table(self):
        for i in range(self.size):
            print(f"#{i+1}\t{self.table[i]}")
        print("---------------------------")


def calculate_key(s):
    return sum(ord(ch) for ch in s)


# -----------------------------
print(" ***** Fun with hashing *****")
inp = input("Enter Input : ").split("/")
size, maxCol = inp[0].split()
hashmap = HashTable(int(size), int(maxCol))

for i in inp[1].split(","):
    key, value = i.split()
    data = Data(key, value)
    if not hashmap.check_full():
        hashmap.add_to_table(data)
        hashmap.show_table()
    else:
        print("This table is full !!!!!!")
        break
    
