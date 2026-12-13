def bon(w):
	### Enter Your Code Here ###
    for i in range(0,len(w)):
        if w[i] == w[i-1] and i > 0:
            num = ord(w[i]) - ord('a')+1
            return num*4
    pass
secretCode = input("Enter secret code : ")
print(bon(secretCode))

# ลำดับตัวในอังกฤษที่ซ้ำ * 4