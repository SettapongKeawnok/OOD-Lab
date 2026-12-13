def Combination(input_list, answer=None):
    if answer is None:
        answer = []

    if input_list == []:
        if answer:
            return [answer]
        else:
            return []
    
    with_first = Combination(input_list[1:],answer + [input_list[0]])
    with_out_first = Combination(input_list[1:],answer)
    return with_first + with_out_first


def list_num(text,out = []):
    if len(text) >= 1:
        num = int(text.pop(0))
        out.append(num)
        return list_num(text,out)
    else:
        return out
    
inp = input("Enter Input: ").split()
output = Combination(list_num(inp))
print(f"Output: {output}")


# 0 0 0 | 1 2 3
# 0 0 1 | 1 2  
# 0 1 0 | 1   3
# 0 1 1 | 1    
# 1 0 0 |   2 3
# 1 0 1 |   2  
# 1 1 0 |     3