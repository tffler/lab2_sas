import math
def get_input():
    bk = input()
    len_bk = ""
    idx = 0

    while bk[idx].isdigit():
        len_bk += bk[idx]
        idx += 1
    
    while bk[idx] != "[":
         idx += 1
    bk = eval(bk[idx:]) # list of bk

    a_x, w_x, phase_x = input().split()
    return int(a_x), float(w_x), float(phase_x), len_bk, bk

def cartesian_to_polar(x: int, y: int):
    r = (x**2 + y**2)**0.5
    theta = math.atan2(y, x)
    return f'{r:.2f}', f'{theta:.2f}'

def freq_response(a_x, w_x, phase_x, len_bk, bk: list):
    # summate all of the filters elements
    bk_tot = []
    for lst in bk:
        for i in range(len(lst)):
            if i == len(bk_tot):
                bk_tot.append(0)
            bk_tot[i] += lst[i]

    # calculate based on the euler formula
    re = 0
    im = 0
    for i in range(len(bk_tot)):
        re += bk[i]*math.cos(i*w_x)
        im += -bk[i]*math.sin(i*w_x)
    
    mag, theta = cartesian_to_polar(re, im)
    amp = a_x * mag
    phase = phase_x + math.radians(theta)
    return amp, phase
if phase > 0:
    print(f"y[n] = {amp} cos ({w_x:.2f} + {phase}"  )
elif phase < 0:

elif amp == 0:
    


