import subprocess
import os
import re
import numpy as np
from scipy.optimize import minimize

WORK_DIR = r"C:\Users\Rajesh Kumar Reddy M\.gemini\antigravity\brain\4bc24ecf-7e00-4180-839b-0eb74895b5de\scratch"
NGSPICE = r"C:\Program Files\Qucs-S\bin\ngspice_con.exe"

S1_TEMPLATE = """* Stage 1 Cascode Characterization & Optimization
.lib C:\\Users\\RAJESH~1\\EDA\\IHP-OP~1\\IHP-SG~2\\LIBS~1.TEC\\ngspice\\models\\cornerMOSlv.lib mos_tt

Vdd vdd 0 DC 1.2

Iref1 vdd nb1 DC {iref1}m
Xmb1 nb1 nb1 0 0 sg13_lv_nmos w={w1_b}u l=0.13u ng={ng1_b} m=1 mm_ok=0 as=0 ad=0 pd=0 ps=0 trise=0 z1=0.34e-6 z2=0.38e-6 wmin=0.15e-6 rfmode=1 pre_layout=1
Cbp1 nb1 0 10p
Rbias1 nb1 g1 20k

X1 d1 g1 s1 s1 sg13_lv_nmos w={w1}u l=0.13u ng={ng1} m=1 mm_ok=0 as=0 ad=0 pd=0 ps=0 trise=0 z1=0.34e-6 z2=0.38e-6 wmin=0.15e-6 rfmode=1 pre_layout=1
Ls1 s1 0 {ls1}n
X2 d2 vdd d1 d1 sg13_lv_nmos w={w2}u l=0.13u ng={ng2} m=1 mm_ok=0 as=0 ad=0 pd=0 ps=0 trise=0 z1=0.34e-6 z2=0.38e-6 wmin=0.15e-6 rfmode=1 pre_layout=1

* Input Matching: Port1 -> C_shunt -> C_series -> L_g -> g1
V1 p1 0 DC 0 portnum 1 z0 50
C_in1 p1 0 {cin_sh}p
C_in2 p1 n_in1 {cin_ser}p
Lg1 n_in1 g1 {lg1}n

* Output load of Stage 1
Ld1 d2 n_ld1 {ld1}n
Rd1 n_ld1 vdd {rd1}
C_out d2 p2 10p
V2 p2 0 DC 0 portnum 2 z0 50

.control
op
print i(vdd) d1 d2 g1
sp lin 7 3.2G 3.8G 1
wrdata s1_res.txt s_1_1 s_2_1 s_1_2 s_2_2 nf nfmin
.endc
.end
"""

def eval_s1(params, w1=80.0, ng1=20, verbose=False):
    iref1, ls1, cin_sh, cin_ser, lg1, ld1, rd1 = params
    if any(x <= 0.02 for x in [iref1, ls1, cin_sh, cin_ser, lg1, ld1, rd1]) or iref1 > 1.5 or rd1 > 50:
        return 1e6
    cir = S1_TEMPLATE.format(
        iref1=iref1, w1_b=w1/10.0, ng1_b=max(1, ng1//10),
        w1=w1, ng1=ng1, ls1=ls1, w2=w1, ng2=ng1,
        cin_sh=cin_sh, cin_ser=cin_ser, lg1=lg1, ld1=ld1, rd1=rd1
    )
    with open(os.path.join(WORK_DIR, "s1_opt.cir"), "w") as f:
        f.write(cir)
    res = subprocess.run([NGSPICE, "-b", "s1_opt.cir"], cwd=WORK_DIR, capture_output=True, text=True)
    out = res.stdout + res.stderr
    m = re.search(r"i\(vdd\)\s*=\s*([-\deE.+]+)", out)
    if not m:
        return 1e6
    idd = -float(m.group(1)) * 1e3
    data = np.loadtxt(os.path.join(WORK_DIR, "s1_res.txt"))
    s11 = data[:, 1] + 1j * data[:, 2]
    s21 = data[:, 4] + 1j * data[:, 5]
    nf = data[:, 13]
    nfmin = data[:, 15]
    s11_db = 20 * np.log10(np.abs(s11) + 1e-18)
    s21_db = 20 * np.log10(np.abs(s21) + 1e-18)

    cost = (
        20.0 * np.sum(np.maximum(0.0, s11_db + 15.0)**2)
        + 100.0 * np.sum(np.maximum(0.0, nf - 1.15)**2)
        + 10.0 * np.mean(nf)
        + 5.0 * np.sum(np.maximum(0.0, 12.0 - s21_db)**2)
    )
    if verbose:
        print(f"W1={w1}u Id={idd:.2f}mA | S11=[{s11_db.min():.2f}, {s11_db.max():.2f}]dB | "
              f"S21=[{s21_db.min():.2f}, {s21_db.max():.2f}]dB | NF=[{nf.min():.3f}, {nf.max():.3f}]dB | NFmin={nfmin.max():.3f}dB")
    return cost

for w1, ng1 in [(60.0, 15), (80.0, 20), (100.0, 25)]:
    x0 = [0.6, 0.4, 0.3, 2.0, 4.0, 2.5, 5.0]
    res = minimize(lambda p: eval_s1(p, w1=w1, ng1=ng1), x0, method="Nelder-Mead", options={"maxiter": 180})
    eval_s1(res.x, w1=w1, ng1=ng1, verbose=True)
    print("  params:", [round(float(v), 4) for v in res.x])
