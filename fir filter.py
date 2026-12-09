def get_input():
    h_n = input()
    x_n = input()
    len_hn = ""
    len_xn = ""

    idx = 0

    while h_n[idx].isdigit():
        len_hn += h_n[idx]
        idx += 1
    
    while h_n[idx] != "[":
         idx += 1
    h_n = eval(h_n[idx:])

    idx = 0

    while x_n[idx].isdigit():
        len_xn += x_n[idx]
        idx += 1
        
    while x_n[idx] != "[":
        idx += 1
    
    x_n = eval(x_n[idx:])
    return int(len_hn), int(len_xn), h_n, x_n

def fir_filter(len_hn, len_xn, hn, xn):
    yn = [0] * (len_xn + len_hn - 1)
    for i in range(len(hn)):
        for j in range(len(xn)):
            yn[i + j] += hn[i] * xn[j]
    return yn

len_hn, len_xn, h_n, x_n = get_input()
print(fir_filter(len_hn, len_xn, h_n, x_n))