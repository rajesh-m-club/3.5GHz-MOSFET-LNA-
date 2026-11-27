import subprocess, os, re
import numpy as np
from scipy.optimize import minimize

WORK_DIR = r"C:\Users\Rajesh Kumar Reddy M\.gemini\antigravity\brain\4bc24ecf-7e00-4180-839b-0eb74895b5de\scratch"
NGSPICE = r"C:\Program Files\Qucs-S\bin\ngspice_con.exe"

NETLIST_TEMPLATE = """* Polished 2-stage 3.5 GHz SG13G2 RF LNA Optimization
.lib C:\\Users\\RAJESH~1\\EDA\\IHP-OP~1\\IHP-SG~2\\LIBS~1.TEC\\ngspice\\models\\cornerMOSlv.lib mos_tt

Vdd vdd 0 DC 1.2

* Stage 1 Bias (Current mirror 1:12 to X1)
Iref1 vdd nb1 DC {iref1}m
Xmb1 nb1 nb1 0 0 sg13_lv_nmos w=20u l=0.13u ng=10 m=1 mm_ok=0 as=0 ad=0 pd=0 ps=0 trise=0 z1=0.34e-6 z2=0.38e-6 wmin=0.15e-6 rfmode=1 pre_layout=1
Cbp1 nb1 0 10p
Rbias1 nb1 g1 100k

* Stage 1 Cascode (W=40u ng=20 m=6 -> Wtot=240u)
X1 d1 g1 s1 s1 sg13_lv_nmos w=40u l=0.13u ng=20 m=6 mm_ok=0 as=0 ad=0 pd=0 ps=0 trise=0 z1=0.34e-6 z2=0.38e-6 wmin=0.15e-6 rfmode=1 pre_layout=1
Ls1 s1 0 {ls1}n
X2 d2 vdd d1 d1 sg13_lv_nmos w=40u l=0.13u ng=20 m=6 mm_ok=0 as=0 ad=0 pd=0 ps=0 trise=0 z1=0.34e-6 z2=0.38e-6 wmin=0.15e-6 rfmode=1 pre_layout=1

* Input Matching
V1 p1 0 DC 0 portnum 1 z0 50
C_in_shunt p1 0 {cin_sh}p
C_blk1 p1 n_in1 {cin_ser}p
Lg1 n_in1 g1 {lg1}n

* Interstage
Ld1 d2 n_ld1 {ld1}n
Rd1 n_ld1 vdd {rd1}
C_int d2 g3 {cint}p

* Stage 2 Bias
Iref2 vdd nb2 DC {iref2}m
Xmb2 nb2 nb2 0 0 sg13_lv_nmos w=20u l=0.13u ng=10 m=1 mm_ok=0 as=0 ad=0 pd=0 ps=0 trise=0 z1=0.34e-6 z2=0.38e-6 wmin=0.15e-6 rfmode=1 pre_layout=1
Cbp2 nb2 0 10p
Rbias2 nb2 g3 50k

* Stage 2 CS with Shunt-RC Feedback (W=40u ng=20 m=2 -> Wtot=80u)
X3 d3 g3 s3 s3 sg13_lv_nmos w=40u l=0.13u ng=20 m=2 mm_ok=0 as=0 ad=0 pd=0 ps=0 trise=0 z1=0.34e-6 z2=0.38e-6 wmin=0.15e-6 rfmode=1 pre_layout=1
Ls2 s3 0 {ls2}n
Rf_fb d3 n_fb {rf_fb}
Cf_fb n_fb g3 10p

* Output Matching
Ld2 d3 n_ld2 {ld2}n
Rd2 n_ld2 vdd {rd2}
C_out1 d3 n_out1 {cout1}p
L_out n_out1 p2 {lout}n
C_out2 p2 0 {cout2}p
V2 p2 0 DC 0 portnum 2 z0 50

.control
op
print i(vdd)
sp lin 7 3.2G 3.8G 1
wrdata sp_fast.txt s_1_1 s_2_1 s_1_2 s_2_2 nf
.endc
.end
"""

def calc_k_mu(s11, s21, s12, s22):
    delta = s11 * s22 - s12 * s21
    K = (1.0 - np.abs(s11)**2 - np.abs(s22)**2 + np.abs(delta)**2) / (2.0 * np.abs(s12 * s21) + 1e-18)
    mu = (1.0 - np.abs(s11)**2) / (np.abs(s22 - delta * np.conj(s11)) + np.abs(s12 * s21) + 1e-18)
    return K, mu

best = [1e9, None]

def evaluate(params, verbose=False):
    (iref1, ls1, cin_sh, cin_ser, lg1, ld1, rd1, cint,
     iref2, ls2, rf_fb, ld2, rd2, cout1, lout, cout2) = params
    if any(x <= 0.01 for x in params) or iref1 > 1.5 or iref2 > 1.5 or rf_fb < 80 or rd1 > 50 or rd2 > 50:
        return 1e6

    cir = NETLIST_TEMPLATE.format(
        iref1=iref1, ls1=ls1, cin_sh=cin_sh, cin_ser=cin_ser, lg1=lg1,
        ld1=ld1, rd1=rd1, cint=cint, iref2=iref2, ls2=ls2, rf_fb=rf_fb,
        ld2=ld2, rd2=rd2, cout1=cout1, lout=lout, cout2=cout2
    )
    with open(os.path.join(WORK_DIR, "opt_fast.cir"), "w") as f:
        f.write(cir)
    res = subprocess.run([NGSPICE, "-b", "opt_fast.cir"], cwd=WORK_DIR, capture_output=True, text=True)
    m = re.search(r"i\(vdd\)\s*=\s*([-\deE.+]+)", res.stdout + res.stderr)
    if not m:
        return 1e6
    pdc = 1.2 * (-float(m.group(1)) * 1e3)
    d = np.loadtxt(os.path.join(WORK_DIR, "sp_fast.txt"))
    s11, s21, s12, s22, nf = d[:,1]+1j*d[:,2], d[:,4]+1j*d[:,5], d[:,7]+1j*d[:,8], d[:,10]+1j*d[:,11], d[:,13]
    s11_db = 20*np.log10(np.abs(s11)+1e-18)
    s21_db = 20*np.log10(np.abs(s21)+1e-18)
    s22_db = 20*np.log10(np.abs(s22)+1e-18)
    K, mu = calc_k_mu(s11, s21, s12, s22)

    cost = (
        40.0 * np.sum((s21_db - 17.5)**2)
        + 1200.0 * np.sum(np.maximum(0.0, 17.12 - s21_db)**2)
        + 1200.0 * np.sum(np.maximum(0.0, s21_db - 17.88)**2)
        + 10000.0 * np.sum(np.maximum(0.0, nf - 1.34)**2)
        + 40.0 * np.mean(nf)
        + 150.0 * np.sum(np.maximum(0.0, s11_db + 11.5)**2)
        + 150.0 * np.sum(np.maximum(0.0, s22_db + 11.5)**2)
        + 500.0 * np.sum(np.maximum(0.0, 1.1 - K)**2)
        + 500.0 * np.sum(np.maximum(0.0, 1.05 - mu)**2)
        + 20.0 * max(0.0, pdc - 20.0)**2
    )
    if cost < best[0]:
        best[0], best[1] = cost, list(params)
    if verbose:
        print(f"Pdc={pdc:.2f}mW | S21=[{s21_db.min():.2f},{s21_db.max():.2f}]dB | "
              f"NF=[{nf.min():.3f},{nf.max():.3f}]dB | S11max={s11_db.max():.2f}dB | "
              f"S22max={s22_db.max():.2f}dB | Kmin={K.min():.2f} | mumin={mu.min():.2f} | cost={cost:.2f}")
    return cost

x0 = [0.91, 0.34, 0.19, 4.3, 5.2, 3.2, 1.0, 1.5, 0.68, 0.25, 190.0, 2.27, 8.5, 1.95, 1.0, 0.40]
print("Initial:")
evaluate(x0, verbose=True)
minimize(evaluate, x0, method="Nelder-Mead", options={"maxiter": 160, "xatol": 1e-2, "fatol": 1e-1})
print("After 160 iters:")
evaluate(best[1], verbose=True)
print("Best params:", [round(float(v), 4) for v in best[1]])
