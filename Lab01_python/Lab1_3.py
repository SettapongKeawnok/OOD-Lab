print(" *** Summation of each digit ***")
number = input("Enter a positive number : ")
sum_num = 0
for i in number:
    sum_num += int(i)
print("Summation of each digit = ",sum_num)