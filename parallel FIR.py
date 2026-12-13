import math

# manage input (h_1[n], h_2[n], and x[n]) to output FIR filters as separate lists
# and amplitude, radial frequency, and phase as separate variables
def get_input():
    h1 = input()
    len_h1 = ""
    h2 = input()
    len_h2 = ""
    idx = 0

    while h1[idx].isdigit():
        len_h1 += h1[idx]
        idx += 1
    
    while h1[idx] != "[":
         idx += 1
    bk1 = eval(h1[idx:]) # list of bk

    idx = 0 # reset idx
        
    while h2[idx].isdigit():
        len_h2 += h2[idx]
        idx += 1
    
    while h2[idx] != "[":
         idx += 1
    bk2 = eval(h2[idx:]) # list of bk

    a_x, w_x, phase_x = input().split()
    return int(a_x), float(w_x), float(phase_x), bk1, bk2

# calculate frequency response signal
def freq_response(a_x, w_x, phase_x, bk1, bk2):
    # summate all of the filters elements
    bk_tot = []
    for lst in [bk1, bk2]:
        for i in range(len(lst)):
            if i == len(bk_tot):
                bk_tot.append(0)
            bk_tot[i] += lst[i]

    # calculate based on the euler formula
    re = 0
    im = 0
    for i in range(len(bk_tot)):
        re += bk_tot[i]*math.cos(i*w_x)
        im -= bk_tot[i]*math.sin(i*w_x)

    # convert from cartesian coordinates to polar form
    mag = (re**2 + im**2)**0.5
    theta = math.atan2(im, re)

    amp = a_x * float(mag)
    phase = phase_x + float(theta)
    return amp, phase

# format output
def out(amp, w0, phase):
    final_output = "y[n] = "
    sym = "+"
    final_output += f'{amp:.2f} '
    if amp == 0.00:
        return final_output
    
    if phase < 0:
        sym = "-"
    
    phase = math.fabs(phase)
    final_output += f"cos({w0:.2f}n {sym} {phase:.2f})"
    return final_output

# execute built functions
ax, wx, phasex, bk1, bk2 = get_input()
amp, phase = freq_response(ax, wx, phasex, bk1, bk2)
print(out(amp, wx, phase))