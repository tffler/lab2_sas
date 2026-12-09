def get_input():
    k = int(input())
    len_hn = []
    len_xn = ""
    idx = 0

    h = []
    while k > 0:
        h_n = input()
        idx = 0

        while h_n[idx].isdigit():
            curr = ""
            curr += h_n[idx]
            idx += 1
        len_hn.append(int(curr))
        
        while h_n[idx] != "[":
            idx += 1

        h_n = eval(h_n[idx:])
        h.append(h_n)
        k -= 1

    idx = 0 

    x_n = input()

    while x_n[idx].isdigit():
        len_xn += x_n[idx]
        idx += 1
        
    while x_n[idx] != "[":
        idx += 1

    x_n = eval(x_n[idx:])
    return len_hn, int(len_xn), h, x_n

def fir_filter(len_hn: list, len_xn, h: list, xn):
    yl = len_xn
    lst = [0] * yl
    idx = 0
    curr = xn
    while idx < len(len_hn):
        curr_h = h[idx]
        for _ in range(len(curr_h)-1):
            lst.append(0)
        yn = lst.copy()
        for i in range(len(curr_h)):
            for j in range(len(curr)):
                yn[i + j] += curr_h[i] * curr[j]
        curr = yn
        idx += 1
    return yn

len_hn, len_xn, h_n, x_n = get_input()
result = fir_filter(len_hn, len_xn, h_n, x_n)
print(f'{len(result)}: {result}')




