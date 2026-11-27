import subprocess
import os
import re

WORK_DIR = r"C:\Users\Rajesh Kumar Reddy M\.gemini\antigravity\brain\4bc24ecf-7e00-4180-839b-0eb74895b5de\scratch"
NGSPICE = r"C:\Program Files\Qucs-S\bin\ngspice_con.exe"

TEMPLATE = """* Device characterization
.lib C:\\Users\\RAJESH~1\\EDA\\IHP-OP~1\\IHP-SG~2\\LIBS~1.TEC\\ngspice\\models\\cornerMOSlv.lib mos_tt

X1 d g 0 0 sg13_lv_nmos w={w}u l=0.13u ng={ng} m=1 mm_ok=0 as=0 ad=0 pd=0 ps=0 trise=0 z1=0.34e-6 z2=0.38e-6 wmin=0.15e-6 rfmode=1 pre_layout=1

Vgs g_dc 0 DC {vgs}
Lchoke g_dc g 100u
V1 g_rf 0 DC 0 portnum 1 z0 50
Cblock1 g_rf g 1u

Vds d_dc 0 DC {vds}
Lchoke2 d_dc d 100u
V2 d_rf 0 DC 0 portnum 2 z0 50
Cblock2 d_rf d 1u

.control
op
print i(vds)
sp lin 3 3.2G 3.8G 1
print frequency s_1_1 s_2_1 s_1_2 s_2_2 nf nfmin
.endc
.end
"""

configs = [
    (80.0, 20, 0.55, 0.6),
    (80.0, 20, 0.65, 0.6),
    (120.0, 30, 0.55, 0.6),
    (120.0, 30, 0.65, 0.6),
    (160.0, 40, 0.60, 0.6),
    (60.0, 15, 0.65, 0.8),
]

for w, ng, vgs, vds in configs:
    cir_path = os.path.join(WORK_DIR, "char_dev.cir")
    with open(cir_path, "w") as f:
        f.write(TEMPLATE.format(w=w, ng=ng, vgs=vgs, vds=vds))
    res = subprocess.run([NGSPICE, "-b", "char_dev.cir"], cwd=WORK_DIR, capture_output=True, text=True)
    out = res.stdout + res.stderr
    id_m = re.search(r"i\(vds\)\s*=\s*([-\deE.+]+)", out)
    id_val = -float(id_m.group(1))*1e3 if id_m else 0.0
    print(f"W={w}u*ng={ng} (Wtot={w*ng}u) Vgs={vgs} Vds={vds} => Id={id_val:.2f} mA")
    for line in out.splitlines():
        if line.strip().startswith("1\t"):
            print("  @3.5GHz:", line.strip())
