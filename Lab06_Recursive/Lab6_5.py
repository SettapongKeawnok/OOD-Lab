inp = input("Purity and Weight needed: ").split()
pur = int(inp[0])
weight = int(inp[1])
memo = {} # เก็บคู่ของน้ำหนักที่ได้

def fibo(num):
    if num == 2 or num == 1:
        return 1
    elif num == 0:
        return 0
    else:
        return fibo(num-1)+fibo(num-2)
    
def cal_weight(p,w):
    global memo
    if p == 1:
        return w
    
    if (p, w) in memo:
        return memo[(p, w)]
    
    if p == 1:
        memo[(p, w)] = w
        return w
    
    ck_prev = fibo(p - 1)
    max_total = -1

    sum_1 = 2 * w+1 - ck_prev
    if sum_1 >= 2 :
        sum_ab = sum_1
        a_candidates = {sum_ab//2,sum_ab+1//2} # แบ่งครึ่ง 
        def loop_a(inp,sum_num):
            nonlocal max_total
            if len(inp):
                a = inp.pop()
                b = sum_num - a
                if a >= 1 and b >= 1:
                    weight_a = cal_weight(p-1, a)
                    weight_b = cal_weight(p-1, b)
                    if weight_a >= 1 and weight_b >= 1:
                        total = weight_a+weight_b
                        if total > max_total:
                            max_total = total
                return loop_a(inp,sum_num)
            
        loop_a(a_candidates,sum_ab)
            
    memo[(p, w)] = max_total if max_total != -1 else -1
    return memo[(p, w)]
    
max_weight = cal_weight(pur, weight)
print(f"Total weight of used minerals with Purity 1 : {max_weight}")
# new_w = w_a + w_b + ck//2
# ck = fibo(pur)
print("Hacked")