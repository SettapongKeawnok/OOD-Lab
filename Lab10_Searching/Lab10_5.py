def partition(l, count, limit):
    group = [0]*count
    
    def assign_jobs(i):
        if i == len(l):
            return True
        temps = set()
        for j in range(count):
            if group[j] + l[i] <= limit and group[j] not in temps:
                group[j] += l[i]
                if assign_jobs(i + 1):
                    return True
                group[j] -= l[i]
                temps.add(group[j])
        return False
    return assign_jobs(0)

def binary_search(l,num):
    left, right = max(l), sum(l)
    ans = right
    while left <= right:
        mid = (left + right) // 2
        if partition(l, num, mid):
            ans = mid
            right = mid - 1
        else:
            left = mid + 1
    return ans

inp = input("Enter jobs and number of workers : ").split("/")
count = int(inp[1])
temp = inp[0].split()
work = []
for i in temp:
    work.append(int(i))
ans = binary_search(work, count)
print(f"Minimum time to complete jobs with {count} workers is {ans}")