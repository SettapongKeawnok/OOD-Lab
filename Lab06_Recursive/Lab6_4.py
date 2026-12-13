print(" *** Water Flow ***")
inp = input("Input rows,cols/data1,data2,.../start_row,start_col : ").split("/")
size = inp[0].split(",")
input_map = inp[1].split(",")
start = inp[2].split(",")
row = int(size[0])-1
col = int(size[1])-1
w_map = [[int(ch) for ch in s] for s in input_map]

def flood(curren_map,s_row,s_colum, max_row = row, max_col = col):
    if s_row < 0 or s_row > max_row or s_colum < 0 or s_colum > max_col:
        return
    
    temp = curren_map[s_row][s_colum]
    if temp == 0:
        return
    curren_map[s_row][s_colum] = 0

    # print("Row",s_row-1,s_row,s_row+1,"Colum",s_colum-1,s_colum,s_colum+1)

    if 0 <= s_row-1 and temp >= curren_map[s_row-1][s_colum]:
        flood(curren_map,s_row-1,s_colum,max_row,max_col)

    if 0 <= s_colum-1 and temp >= curren_map[s_row][s_colum-1]:
        flood(curren_map,s_row,s_colum-1,max_row,max_col)

    if s_colum+1 <= max_col and temp >= curren_map[s_row][s_colum+1]:
        flood(curren_map,s_row,s_colum+1,max_row,max_col)
        
    if s_row+1 <= max_row and temp >= curren_map[s_row+1][s_colum]:
        flood(curren_map,s_row+1,s_colum,max_row,max_col)


def check_data(row,col,max_r,max_c):
    if ((row < 0 or row > 9) or (col < 0 or col > 9)) or (row > max_r or  col > max_c):
        return 0
    else:
        return 1

count_r = 0
count_c = 0
def print_map(map,count_r,count_c):
    if count_c <= col:
        print(map[count_r][count_c],end="")
        count_c+= 1
        print_map(map,count_r,count_c)
    else:
        if count_r <= row-1:
            count_c = 0
            print()
            count_r += 1
            print_map(map,count_r,count_c)
        else:
            return

    
if not check_data(row,col,row,col):
    print("Error: Rows and columns must be between 1 and 9")
else:
    check = check_data(int(start[0]),int(start[1]),row,col)
    if not check:
        print("Error: Start coordinates are out of grid bounds")
    else:
        flood(w_map,int(start[0]),int(start[1]),row,col)
        print_map(w_map,count_r,count_c)

#  x
# x x
#  x

# 13361
# 86412
# 83455
# 09591
# 34223