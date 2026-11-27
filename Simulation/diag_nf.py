import subprocess, os

WORK_DIR = r"C:\Users\Rajesh Kumar Reddy M\.gemini\antigravity\brain\4bc24ecf-7e00-4180-839b-0eb74895b5de\scratch"
NGSPICE = r"C:\Program Files\Qucs-S\bin\ngspice_con.exe"

CIR = """* Check NFmin vs ng and m
.lib C:\\Users\\RAJESH~1\\EDA\\IHP-OP~1\\IHP-SG~2\\LIBS~1.TEC\\ngspice\\models\\cornerMOSlv.lib mos_tt
Vdd vdd 0 DC 1.2
Vg1 g1_dc 0 DC {vg1}
Lch g1_dc g1 100u
X1 d1 g1 s1 s1 sg13_lv_nmos w={w}u l=0.13u ng={ng} m={m} mm_ok=0 as=0 ad=0 pd=0 ps=0 trise=0 z1=0.34e-6 z2=0.38e-6 wmin=0.15e-6 rfmode=1 pre_layout=1
Ls1 s1 0 {ls1}n
X2 d2 vdd d1 d1 sg13_lv_nmos w={w}u l=0.13u ng={ng} m={m} mm_ok=0 as=0 ad=0 pd=0 ps=0 trise=0 z1=0.34e-6 z2=0.38e-6 wmin=0.15e-6 rfmode=1 pre_layout=1
V1 p1 0 DC 0 portnum 1 z0 50
Cblk p1 n1 10p
Lg1 n1 g1 {lg1}n
Ld1 d2 vdd 2.5n
Cout d2 p2 10p
V2 p2 0 DC 0 portnum 2 z0 50
.control
op
print i(vdd)
sp lin 3 3.2G 3.8G 1
print frequency db(s_1_1) db(s_2_1) nf nfmin rn
.endc
.end
"""

for w, ng, m, vg1, ls1, lg1 in [
    (40, 20, 1, 0.72, 0.5, 10.0),
    (40, 20, 2, 0.70, 0.4, 5.0),
    (40, 20, 4, 0.68, 0.3, 2.5),
    (80, 10, 1, 0.70, 0.4, 5.0),
    (160, 20, 1, 0.68, 0.3, 3.0),
]:
    with open(os.path.join(WORK_DIR, "sweep_m.cir"), "w") as f:
        f.write(CIR.format(w=w, ng=ng, m=m, vg1=vg1, ls1=ls1, lg1=lg1))
    res = subprocess.run([NGSPICE, "-b", "sweep_m.cir"], cwd=WORK_DIR, capture_output=True, text=True)
    print(f"=== W={w}u ng={ng} m={m} (Wtot={w*m}u) ===")
    for line in (res.stdout + res.stderr).splitlines():
        if any(k in line for k in ["i(vdd)", "1\t3.5000"]):
            print(" ", line.strip())
