class HashTable:
    def __init__(self, size, maxCollision, Threshold):
        self.size = int(size)
        self.maxCollision = int(maxCollision)
        self.Threshold = int(Threshold)
        self.table = self.create_table()
        self.history_data = []
        self.is_full = False
        self.count = 0

    def create_table(self):
        return [None] * self.size

    def hashing(self, key_sum, probe):
        return (key_sum + pow(probe, 2)) % self.size
    
    def rehashing(self):
        new_size = self.find_prime(self.size*2)
        self.size = new_size
        self.table = self.create_table()
        for i in self.history_data:
            self.add_to_table(i)

    def find_prime(self, num):
        def is_prime(n):
            if n < 2:
                return False
            for i in range(2, int(n**0.5) + 1):
                if n % i == 0:
                    return False
            return True
        while not is_prime(num):
            num += 1
        return num
        
    def check_full(self):
        return all(self.table)
    
    def check_over(self):
        next_count = self.count + 1
        cal_Threshold = (next_count / self.size)*100
        if cal_Threshold >= self.Threshold:
            return True
        else:
            return False

    def add_to_table(self, data, probe=0):
        key_sum = data
        if self.check_over():
            print('****** Data over threshold - Rehash !!! ******')
            self.rehashing()
            probe = 0
        if probe == self.maxCollision:
            print("****** Max collision - Rehash !!! ******")
            self.rehashing()
            probe = 0
        index = self.hashing(key_sum, probe)
        if self.table[index] is None:
            self.table[index] = data
            if data not in self.history_data:
                self.history_data.append(data)
                self.count += 1
        else:
            print(f"collision number {probe+1} at {index}")
            self.add_to_table(data, probe+1)

    def show_table(self):
        for i in range(self.size):
            print(f"#{i+1}\t{self.table[i]}")
        print("----------------------------------------")

print(" ***** Rehashing *****")
inp = input("Enter Input : ").split("/")
size, maxCol, Threshold = inp[0].split()
hashmap = HashTable(size, maxCol, Threshold)
print("Initial Table :")
hashmap.show_table()
for i in inp[1].split():
    print(f"Add : {i}")
    hashmap.add_to_table(int(i))
    hashmap.show_table()