# 3.5 GHz RF Low-Noise Amplifier (LNA) --- IHP SG13G2

A transistor-level RFIC design and simulation project for a 3.5 GHz
low-noise amplifier, developed in Qucs-S using the IHP SG13G2 PDK and
Ngspice.

This repository contains two designs: - **Single-stage baseline:**
`Models/LNA.sch` - **Two-stage optimized design:**
`Models/LNA_Optimized.sch`

All performance figures are simulated results, not fabricated-silicon
measurements.

## Design targets

The intended operating band is **3.2--3.8 GHz**, centered at **3.5
GHz**. The two-stage design is evaluated against these requirements:

  Parameter                          Requirement
  -------------------------- -------------------
  Forward gain (S21)                   17--18 dB
  Noise figure                         \< 1.4 dB
  Input return loss (S11)              \< −10 dB
  Output return loss (S22)             \< −10 dB
  Stability                    K \> 1 and μ \> 1
  Nominal supply                           1.2 V

Matching and noise requirements are evaluated across the complete
operating band.

## Repository structure

``` text
LNA_Project/
├── .spiceinit
├── NMOS_rf.lib
├── NMOS_rf_opt.lib
├── Models/
│   ├── LNA.sch
│   ├── LNA.dat.ngspice
│   ├── LNA_Optimized.sch
│   └── LNA_Optimized.dat.ngspice
├── Schematics/
│   ├── lna_schematic_and_simulation.png
│   └── lna_optimisied_schematic_and_simulation.png
├── Reports/
│   └── LNA_Optimized_Report.md
├── Results/
│   ├── noise_figure.png
│   ├── sparameters.png
│   └── stability.png
└── Simulation/
    ├── .spiceinit
    ├── char_device.py
    ├── diag_nf.py
    ├── lin_test.cir
    ├── LNA_Optimized.cir
    ├── LNA_Optimized_sp.txt
    ├── optimize_lna.py
    ├── opt_stage1.py
    ├── sim_linearity.py
    ├── tran_lin.txt
    └── verify_final.py
```

## 1. Single-stage baseline LNA

**Native schematic:** `Models/LNA.sch`\
**Schematic image:** `Schematics/lna_schematic_and_simulation.png`

This is the baseline single-stage design, including its RF input
network, active gain stage, bias circuitry, and output coupling/matching
network.

### Reported simulated performance

  Parameter                                         Result
  ------------------------------- ------------------------
  S21 at 3.5 GHz                                  18.96 dB
  Noise figure at 3.5 GHz                         1.477 dB
  Minimum noise figure reported                   1.368 dB
  S11 at 3.5 GHz                                 −10.61 dB
  S22 at 3.5 GHz                                 −15.61 dB
  S12 at 3.5 GHz                                 −34.94 dB
  Supply voltage                                     1.2 V
  DC power                          approximately 17.35 mW

### Reported performance over 3.2--3.8 GHz

  Parameter                            Result
  ------------------------- -----------------
  S21 range                   17.01--18.96 dB
  Worst-case noise figure            1.538 dB
  Worst S11                         −10.53 dB
  Worst S22                          −3.71 dB

The baseline design demonstrates useful gain near 3.5 GHz. Its reported
band-wide limitations are noise figure above 1.4 dB and degraded output
matching near the band edges.

### Preliminary stability and linearity

  Parameter                                                     Reported value
  -------------------------------------------------- -------------------------
  Minimum Rollett K in operating-band check                             2.6195
  Minimum K in wide sweep                                               1.5416
  Wide-sweep stability-related determinant maximum                      0.9987
  Minimum μ in wide sweep                                               1.0000
  Preliminary IIP3 estimate                             approximately −7.7 dBm
  Preliminary sum-frequency IIP2 estimate              approximately +10.5 dBm

The baseline stability and linearity figures are preliminary. The
original linearity test conditions and extraction procedure should be
re-verified before these values are treated as final characterization.

## 2. Two-stage optimized LNA

**Native schematic:** `Models/LNA_Optimized.sch`\
**Schematic image:**
`Schematics/lna_optimisied_schematic_and_simulation.png`\
**Detailed report:** `Reports/LNA_Optimized_Report.md`

The optimized design uses two RF gain stages with dedicated biasing and
passive RF networks. Its input, interstage, and output matching networks
were optimized for the required gain, noise, matching, and stability
specifications across 3.2--3.8 GHz.

### Specification compliance

  -------------------------------------------------------------------------
  Parameter                   Required Reported result over Status
                         specification         3.2--3.8 GHz 
  --------------- -------------------- -------------------- ---------------
  S21                        17--18 dB    17.264--17.605 dB PASS

  Noise figure               \< 1.4 dB      1.304--1.398 dB PASS

  S11                        \< −10 dB         ≤ −11.446 dB PASS

  S22                        \< −10 dB         ≤ −14.760 dB PASS

  S12               Preferred ≤ −30 dB         ≤ −41.556 dB PASS

  Rollett K                       \> 1 Minimum 7.86 in band PASS

  μ                               \> 1 Minimum 4.50 in band PASS

  DC power at 1.2    ≤ 20 mW preferred            19.383 mW PASS
  V                                                         
  -------------------------------------------------------------------------

The report also gives minimum K = 7.13 and minimum μ = 1.66 over its
wider 2--5 GHz stability sweep. These are wider-sweep minima, distinct
from the operating-band minima.

### S-parameters, noise figure, and stability

  -----------------------------------------------------------------------------
    Frequency S21 (dB)  S11 (dB)  S22 (dB)  S12 (dB)  NF (dB)        K        μ
        (GHz)                                                          
  ----------- -------- --------- --------- --------- -------- -------- --------
         3.20   17.264   −11.446   −14.760   −44.201    1.314    10.03     4.50

         3.30   17.459   −13.978   −16.131   −43.551    1.305     9.49     4.99

         3.40   17.571   −17.310   −17.543   −42.991    1.305     9.04     5.50

         3.50   17.605   −20.992   −18.924   −42.518    1.314     8.66     6.03

         3.60   17.566   −20.961   −20.153   −42.126    1.332     8.34     6.55

         3.70   17.459   −17.457   −21.055   −41.807    1.360     8.08     6.99

         3.80   17.293   −14.374   −21.467   −41.556    1.398     7.86     7.30
  -----------------------------------------------------------------------------

### DC operating point

  ---------------------------------------------------------------------------------
  Device   Subcircuit     W / L /       VGS (V)     VDS (V)     VBS (V)     ID (mA)
                          fingers /                                     
                          m                                             
  -------- -------------- --------- ----------- ----------- ----------- -----------
  X1       LNA_OPT_STG1   40 µm /         0.697       0.512       0.000      11.331
                          0.13 µm /                                     
                          20 / 6                                        

  X2       LNA_OPT_STG1   40 µm /         0.688       0.677       0.000      11.331
                          0.13 µm /                                     
                          20 / 6                                        

  X3       LNA_OPT_STG2   40 µm /         0.644       1.173       0.000       3.152
                          0.13 µm /                                     
                          20 / 2                                        

  Xmb1     LNA_OPT_BIAS   20 µm /         0.697       0.697       0.000       1.020
                          0.13 µm /                                     
                          10 / 1                                        

  Xmb2     LNA_OPT_BIAS   20 µm /         0.644       0.644       0.000       0.650
                          0.13 µm /                                     
                          10 / 1                                        
  ---------------------------------------------------------------------------------

  Power metric             Reported result
  ---------------------- -----------------
  Supply voltage                     1.2 V
  Total supply current           16.153 mA
  Total DC power                 19.383 mW

### Two-tone linearity

The optimized-design report describes a two-tone transient/FFT test at
3.49 GHz and 3.51 GHz (20 MHz spacing), using −35 dBm and −30 dBm per
tone.

  --------------------------------------------------------------------------------
     Input power  Reported IIP3  Reported OIP3   Difference-product    Sum-product
        per tone                                               IIP2           IIP2
  -------------- -------------- -------------- -------------------- --------------
         −35 dBm     −13.68 dBm      +3.72 dBm           +26.91 dBm     −20.27 dBm

         −30 dBm     −12.12 dBm      +5.03 dBm           +27.13 dBm     −19.87 dBm
  --------------------------------------------------------------------------------

These are simulation-derived estimates from the current two-tone
testbench. Their variation with input level should be considered when
interpreting the intercept points. A broader input-power sweep and
verification of the FFT extraction procedure are recommended before
treating them as final linearity specifications.

## 3. Optimized-design result plots

### S-parameters

![S-parameter simulation](Results/sparameters.png)

### Noise figure

![Noise figure simulation](Results/noise_figure.png)

### Stability

![Stability simulation](Results/stability.png)

## 4. Tools and model dependencies

  -----------------------------------------------------------------------
  Tool / library                      Role
  ----------------------------------- -----------------------------------
  Qucs-S 26.1.1                       Schematic capture, simulation
                                      setup, and plotting

  Ngspice 46                          Circuit simulation backend

  IHP SG13G2 PDK                      Process-specific device models

  IHP SG13G2 RF NMOS                  RF transistor model, used with
                                      `rfmode=1`

  OSDI model files                    Compact-model support required by
                                      the PDK Ngspice setup

  Python                              Simulation automation,
                                      characterization, optimization, and
                                      result processing
  -----------------------------------------------------------------------

The PDK is an external dependency. Obtain it from its official
distribution, review its license, and configure local model paths. Do
not commit foundry model files or other restricted PDK content unless
the license explicitly permits redistribution.

### Reproducing the simulations

1.  Install a compatible Qucs-S version and Ngspice backend.
2.  Obtain and configure the IHP SG13G2 PDK.
3.  Configure the required OSDI model files and the appropriate MOS
    corner library.
4.  Check the local paths in `.spiceinit` and the Qucs-S schematic
    simulation setup.
5.  Open `Models/LNA.sch` for the baseline design or
    `Models/LNA_Optimized.sch` for the optimized two-stage design.
6.  Run the relevant DC, S-parameter, noise, stability, and transient
    simulations.
7.  Use scripts in `Simulation/` for associated characterization and
    optimization tasks.

The `.spiceinit` files contain local simulator configuration and may
need path updates on another machine. The exact PDK release/commit and
model corner should be recorded when confirmed; they are not guessed
here.

## 5. Current assessment and future work

According to the current optimized-design report, the two-stage design
meets the listed gain, noise figure, S11, S22, and operating-band
stability requirements over 3.2--3.8 GHz. These are reported simulation
results and should be independently reproduced from the committed
schematic and testbenches before being treated as final sign-off.

Recommended additional verification:

-   Re-run analyses from a clean Qucs-S/Ngspice session.
-   Confirm plots correspond to the committed `LNA_Optimized.sch` and
    current model libraries.
-   Perform denser frequency sweeps near band edges.
-   Run process, voltage, temperature, and passive-component variation
    analysis where supported.
-   Re-verify two-tone linearity with an input-power sweep.
-   Record exact PDK release/commit, model corner, simulator settings,
    and testbench conditions.
-   Keep simulated results clearly distinguished from measured silicon
    results.

## Disclaimer

This is an educational and portfolio RFIC design project. All reported
performance figures are simulated and depend on the selected PDK models,
simulator configuration, device corner, and testbench. They are not
fabricated-chip measurements or production-qualified specifications.
