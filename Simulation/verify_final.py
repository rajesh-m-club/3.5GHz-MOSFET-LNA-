import subprocess, os, re
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

SIM_DIR = r"C:\Users\Rajesh Kumar Reddy M\EDA\LNA_Project\Simulation"
RES_DIR = r"C:\Users\Rajesh Kumar Reddy M\EDA\LNA_Project\Results"
NGSPICE = r"C:\Program Files\Qucs-S\bin\ngspice_con.exe"

os.makedirs(RES_DIR, exist_ok=True)

# Clean rounded component values (with iref1=1.02mA for Pdc < 20mW)
CIRCUIT = """* Final Verified Two-Stage 3.5 GHz IHP SG13G2 RF LNA
.lib C:\\Users\\RAJESH~1\\EDA\\IHP-OP~1\\IHP-SG~2\\LIBS~1.TEC\\ngspice\\models\\cornerMOSlv.lib mos_tt
.include C:\\Users\\RAJESH~1\\EDA\\LNA_PR~1\\NMOS_rf_opt.lib

* Supply
Vdd vdd 0 DC 1.2

* Stage 1 Bias (1:12 current mirror to X1)
Iref1 vdd nb1 DC 1.02m
Xmb1 nb1 nb1 0 0 LNA_OPT_BIAS
Cbp1 nb1 0 10p
Rbias1 nb1 g1 100k

* Stage 1 Cascode (X1 CS + X2 CG, W=40u ng=20 m=6 -> Wtot=240u)
X1 d1 g1 s1 s1 LNA_OPT_STG1
Ls1 s1 0 0.352n
X2 d2 vdd d1 d1 LNA_OPT_STG1

* Input Matching Network
V1 p1 0 DC 0 portnum 1 z0 50
C_in_shunt p1 0 0.187p
C_blk1 p1 n_in1 4.21p
Lg1 n_in1 g1 5.35n

* Interstage Network
Ld1 d2 n_ld1 3.11n
Rd1 n_ld1 vdd 1.0
C_int d2 g3 1.60p

* Stage 2 Bias (1:4 current mirror to X3)
Iref2 vdd nb2 DC 0.65m
Xmb2 nb2 nb2 0 0 LNA_OPT_BIAS
Cbp2 nb2 0 10p
Rbias2 nb2 g3 50k

* Stage 2 CS with Shunt-RC Feedback (W=40u ng=20 m=2 -> Wtot=80u)
X3 d3 g3 s3 s3 LNA_OPT_STG2
Ls2 s3 0 0.242n
Rf_fb d3 n_fb 149
Cf_fb n_fb g3 10p

* Output Matching Network
Ld2 d3 n_ld2 2.11n
Rd2 n_ld2 vdd 8.44
C_out1 d3 n_out1 2.22p
L_out n_out1 p2 1.01n
C_out2 p2 0 0.402p
V2 p2 0 DC 0 portnum 2 z0 50

.control
op
print vdd#branch
print v(d1) v(d2) v(d3) v(g1) v(g3) v(s1) v(s3) v(nb1) v(nb2)
print @N.X1.XCORE.Nsg13_lv_nmos[ids] @N.X2.XCORE.Nsg13_lv_nmos[ids] @N.X3.XCORE.Nsg13_lv_nmos[ids]
print @N.Xmb1.XCORE.Nsg13_lv_nmos[ids] @N.Xmb2.XCORE.Nsg13_lv_nmos[ids]
sp lin 301 2.0G 5.0G 1
wrdata LNA_Optimized_sp.txt s_1_1 s_2_1 s_1_2 s_2_2 nf
.endc
.end
"""

cir_path = os.path.join(SIM_DIR, "LNA_Optimized.cir")
with open(cir_path, "w") as f:
    f.write(CIRCUIT)

# Copy .spiceinit to SIM_DIR so ngspice loads OSDI cleanly
spiceinit_src = r"C:\Users\Rajesh Kumar Reddy M\.gemini\antigravity\brain\4bc24ecf-7e00-4180-839b-0eb74895b5de\scratch\.spiceinit"
with open(spiceinit_src, "r") as f:
    si = f.read()
with open(os.path.join(SIM_DIR, ".spiceinit"), "w") as f:
    f.write(si)

res = subprocess.run([NGSPICE, "-b", "LNA_Optimized.cir"], cwd=SIM_DIR, capture_output=True, text=True)
out = res.stdout + res.stderr
print("=== NGSPICE OP OUTPUT ===")
for line in out.splitlines():
    if any(k in line for k in ["vdd#branch", "v(", "ids]", "Error", "Warning"]):
        print(" ", line.strip())

d = np.loadtxt(os.path.join(SIM_DIR, "LNA_Optimized_sp.txt"))
freq = d[:, 0]
freq_ghz = freq / 1e9
s11 = d[:, 1] + 1j * d[:, 2]
s21 = d[:, 4] + 1j * d[:, 5]
s12 = d[:, 7] + 1j * d[:, 8]
s22 = d[:, 10] + 1j * d[:, 11]
nf = d[:, 13]

s11_db = 20 * np.log10(np.abs(s11) + 1e-18)
s21_db = 20 * np.log10(np.abs(s21) + 1e-18)
s12_db = 20 * np.log10(np.abs(s12) + 1e-18)
s22_db = 20 * np.log10(np.abs(s22) + 1e-18)

delta = s11 * s22 - s12 * s21
abs_delta = np.abs(delta)
K = (1.0 - np.abs(s11)**2 - np.abs(s22)**2 + abs_delta**2) / (2.0 * np.abs(s12 * s21) + 1e-18)
mu = (1.0 - np.abs(s11)**2) / (np.abs(s22 - delta * np.conj(s11)) + np.abs(s12 * s21) + 1e-18)
mu_p = (1.0 - np.abs(s22)**2) / (np.abs(s11 - delta * np.conj(s22)) + np.abs(s12 * s21) + 1e-18)

print("\n=== EXACT VALUES AT 3.2 - 3.8 GHz ===")
print(f"{'Freq(GHz)':>9} | {'S21(dB)':>8} | {'S11(dB)':>8} | {'S22(dB)':>8} | {'S12(dB)':>8} | {'NF(dB)':>7} | {'K':>6} | {'mu':>6} | {'mu_p':>6} | {'|Delta|':>7}")
for target_f in [3.2, 3.3, 3.4, 3.5, 3.6, 3.7, 3.8]:
    idx = np.argmin(np.abs(freq_ghz - target_f))
    print(f"{freq_ghz[idx]:9.2f} | {s21_db[idx]:8.3f} | {s11_db[idx]:8.3f} | {s22_db[idx]:8.3f} | "
          f"{s12_db[idx]:8.3f} | {nf[idx]:7.3f} | {K[idx]:6.2f} | {mu[idx]:6.2f} | {mu_p[idx]:6.2f} | {abs_delta[idx]:7.3f}")

mask = (freq_ghz >= 3.2) & (freq_ghz <= 3.8)
print("\n=== BAND SUMMARY (3.2 - 3.8 GHz) ===")
print(f"S21: [{s21_db[mask].min():.3f}, {s21_db[mask].max():.3f}] dB")
print(f"NF : [{nf[mask].min():.3f}, {nf[mask].max():.3f}] dB")
print(f"S11: max {s11_db[mask].max():.3f} dB")
print(f"S22: max {s22_db[mask].max():.3f} dB")
print(f"S12: max {s12_db[mask].max():.3f} dB")
print(f"K  : min {K.min():.2f} (2-5 GHz), min {K[mask].min():.2f} (3.2-3.8 GHz)")
print(f"mu : min {mu.min():.2f} (2-5 GHz), min {mu[mask].min():.2f} (3.2-3.8 GHz)")

# Plot 1: S-parameters
fig, ax = plt.subplots(figsize=(9, 5.5))
ax.plot(freq_ghz, s21_db, label="S21 (dB)", lw=2, color="#1f77b4")
ax.plot(freq_ghz, s11_db, label="S11 (dB)", lw=1.8, color="#d62728")
ax.plot(freq_ghz, s22_db, label="S22 (dB)", lw=1.8, color="#2ca02c")
ax.plot(freq_ghz, s12_db, label="S12 (dB)", lw=1.5, ls="--", color="#9467bd")
ax.axvspan(3.2, 3.8, color="gold", alpha=0.15, label="Target Band (3.2-3.8 GHz)")
ax.axhline(17.0, color="#1f77b4", ls=":", lw=1, alpha=0.7)
ax.axhline(18.0, color="#1f77b4", ls=":", lw=1, alpha=0.7)
ax.axhline(-10.0, color="gray", ls=":", lw=1, alpha=0.7)
ax.set_xlabel("Frequency (GHz)")
ax.set_ylabel("Magnitude (dB)")
ax.set_title("Optimized Two-Stage 3.5 GHz IHP SG13G2 LNA — S-Parameters")
ax.set_xlim(2.0, 5.0)
ax.set_ylim(-50, 22)
ax.grid(True, alpha=0.3)
ax.legend(loc="lower left", ncol=2)
plt.tight_layout()
plt.savefig(os.path.join(RES_DIR, "sparameters.png"), dpi=180)
plt.close()

# Plot 2: Noise Figure
fig, ax = plt.subplots(figsize=(9, 4.5))
ax.plot(freq_ghz, nf, label="Noise Figure (dB)", lw=2, color="#e6550d")
ax.axvspan(3.2, 3.8, color="gold", alpha=0.15, label="Target Band (3.2-3.8 GHz)")
ax.axhline(1.4, color="red", ls="--", lw=1.2, label="Spec Limit (1.4 dB)")
ax.set_xlabel("Frequency (GHz)")
ax.set_ylabel("Noise Figure (dB)")
ax.set_title("Optimized Two-Stage 3.5 GHz IHP SG13G2 LNA — Noise Figure")
ax.set_xlim(2.0, 5.0)
ax.set_ylim(1.0, 2.5)
ax.grid(True, alpha=0.3)
ax.legend(loc="upper right")
plt.tight_layout()
plt.savefig(os.path.join(RES_DIR, "noise_figure.png"), dpi=180)
plt.close()

# Plot 3: Stability Factors
fig, ax = plt.subplots(figsize=(9, 4.5))
ax.plot(freq_ghz, K, label="Rollett K", lw=2, color="#1f77b4")
ax.plot(freq_ghz, mu, label="Stability mu", lw=1.8, color="#2ca02c")
ax.plot(freq_ghz, mu_p, label="Stability mu'", lw=1.8, ls="--", color="#9467bd")
ax.axvspan(3.2, 3.8, color="gold", alpha=0.15, label="Target Band (3.2-3.8 GHz)")
ax.axhline(1.0, color="red", ls="--", lw=1.2, label="Stability Limit (1.0)")
ax.set_xlabel("Frequency (GHz)")
ax.set_ylabel("Stability Factor")
ax.set_title("Optimized Two-Stage 3.5 GHz IHP SG13G2 LNA — Stability (K, mu, mu')")
ax.set_xlim(2.0, 5.0)
ax.set_ylim(0, max(12, min(30, K.max())))
ax.grid(True, alpha=0.3)
ax.legend(loc="upper right")
plt.tight_layout()
plt.savefig(os.path.join(RES_DIR, "stability.png"), dpi=180)
plt.close()
print("Plots saved to", RES_DIR)
