<Qucs Schematic 26.1.1>
<Properties>
  <View=-352,-627,2403,996,0.431552,0,0>
  <Grid=10,10,1>
  <DataSet=LNA.dat>
  <DataDisplay=LNA.dpl>
  <OpenDisplay=0>
  <Script=LNA.m>
  <RunScript=0>
  <showFrame=0>
  <FrameText0=Title>
  <FrameText1=Drawn By:>
  <FrameText2=Date:>
  <FrameText3=Revision:>
</Properties>
<Symbol>
</Symbol>
<Components>
  <SpLib X1 1 510 360 -26 38 0 0 "C:\Users\Rajesh Kumar Reddy M\EDA\LNA_Project\NMOS_rf.lib" 0 "LNA_RF_NMOS_1" 0 "nmos4" 0 "" 0 "1;2;3;4" 0>
  <SpLib X3 1 870 530 -26 38 0 0 "C:\Users\Rajesh Kumar Reddy M\EDA\LNA_Project\NMOS_rf.lib" 0 "LNA_RF_NMOS_1" 0 "nmos4" 0 "" 0 "1;2;3;4" 0>
  <IProbe Pr1 1 510 150 -35 -26 0 3>
  <GND * 1 230 420 0 0 0 0>
  <GND * 1 180 100 0 0 0 2>
  <GND * 1 670 590 0 0 0 0>
  <GND * 1 870 600 0 0 0 0>
  <GND * 1 950 30 0 0 0 0>
  <GND * 1 580 290 0 0 0 0>
  <GND * 1 510 470 0 0 0 0>
  <Pac P1 1 60 390 18 -26 0 1 "1" 1 "50 Ohm" 1 "0 dBm" 0 "1 MHz" 0 "26.85" 0 "true" 0 "false" 0>
  <Pac P2 1 130 220 18 -26 0 1 "2" 1 "50 Ohm" 1 "0 dBm" 0 "1 MHz" 0 "26.85" 0 "true" 0 "false" 0>
  <GND * 1 130 250 0 0 0 0>
  <GND * 1 60 420 0 0 0 0>
  <L L1 1 150 360 -26 10 0 0 "4 nH" 1 "" 0>
  <C C1 1 230 390 17 -26 0 1 "0.4 pF" 1 "" 0 "neutral" 0>
  <C C2 1 320 360 -26 17 0 0 "10 pF" 1 "" 0 "neutral" 0>
  <L L2 1 420 360 -26 10 0 0 "8.5 nH" 1 "" 0>
  <L L4 1 510 440 10 -26 0 1 "0.5367 nH" 1 "" 0>
  <R R3 1 510 530 -26 15 0 0 "100 kOhm" 1 "26.85" 0 "0.0" 0 "0.0" 0 "26.85" 0 "US" 0>
  <C C7 1 670 560 17 -26 0 1 "1 pF" 1 "" 0 "neutral" 0>
  <Idc I1 1 870 400 -69 -26 0 3 "0.7875 mA" 1>
  <Vdc V2 1 950 0 18 -26 0 1 "1.2 V" 1>
  <Vdc V1 1 580 260 18 -26 0 1 "1.14971 V" 1>
  <C C5 1 180 130 17 -26 0 1 "0.8 pF" 1 "" 0 "neutral" 0>
  <C C4 1 240 190 -26 17 0 0 "0.86 pF" 1 "" 0 "neutral" 0>
  <C C3 1 350 190 -26 17 0 0 "10 pF" 1 "" 0 "neutral" 0>
  <L L3 1 510 0 10 -26 0 1 "1.5 nH" 1 "" 0>
  <R R1 1 510 90 15 -26 0 1 "1.5 Ohm" 1 "26.85" 0 "0.0" 0 "0.0" 0 "26.85" 0 "US" 0>
  <C C6 1 640 40 17 -26 0 1 "0.76 pF" 1 "" 0 "neutral" 0>
  <R R2 1 740 50 15 -26 0 1 "1.25 kOhm" 1 "26.85" 0 "0.0" 0 "0.0" 0 "26.85" 0 "US" 0>
  <SPICEINIT SPICEINIT1 1 250 670 -28 18 0 0 "osdi C:/Users/RAJESH~1/EDA/IHP-OP~1/IHP-SG~2/LIBS~1.TEC/ngspice/osdi/psp103.osdi\nosdi C:/Users/RAJESH~1/EDA/IHP-OP~1/IHP-SG~2/LIBS~1.TEC/ngspice/osdi/psp103_nqs.osdi\nosdi C:/Users/RAJESH~1/EDA/IHP-OP~1/IHP-SG~2/LIBS~1.TEC/ngspice/osdi/r3_cmc.osdi\nosdi C:/Users/RAJESH~1/EDA/IHP-OP~1/IHP-SG~2/LIBS~1.TEC/ngspice/osdi/mosvar.osdi\nosdi C:/Users/RAJESH~1/EDA/IHP-OP~1/IHP-SG~2/LIBS~1.TEC/ngspice/osdi/cap_cmomi.osdi\nosdi C:/Users/RAJESH~1/EDA/IHP-OP~1/IHP-SG~2/LIBS~1.TEC/ngspice/osdi/cap_cmomf.osdi" 1>
  <SpLib X2 1 510 230 -16 38 1 2 "C:/Users/Rajesh Kumar Reddy M/EDA/LNA_Project/NMOS_rf.lib" 0 "LNA_RF_NMOS_2" 0 "nmos4" 0 "" 0 "1;2;3;4" 0>
  <SpiceLib SpiceLib1 1 60 850 -11 18 0 0 "C:/Users/RAJESH~1/EDA/IHP-OP~1/IHP-SG~2/LIBS~1.TEC/ngspice/models/cornerMOSlv.lib" 1 "mos_tt" 1>
  <.DC DC1 1 60 570 0 34 0 0 "26.85" 0 "0.001" 0 "1 pA" 0 "1 uV" 0 "no" 0 "150" 0 "no" 0 "none" 0 "CroutLU" 0>
  <.SP SP1 1 50 660 0 56 0 0 "lin" 1 "2.5 GHz" 1 "4.5 GHz" 1 "2000" 1 "no" 0 "1" 0 "2" 0 "no" 0 "no" 0>
  <GND * 1 290 270 0 0 0 0>
  <R R4 1 290 240 15 -26 0 1 "10 kOhm" 1 "26.85" 0 "0.0" 0 "0.0" 0 "26.85" 0 "US" 0>
</Components>
<Wires>
  <510 30 510 60 "" 0 0 0 "">
  <510 -30 640 -30 "" 0 0 0 "">
  <740 -30 740 20 "" 0 0 0 "">
  <640 -30 640 10 "" 0 0 0 "">
  <640 -30 740 -30 "" 0 0 0 "">
  <510 120 640 120 "" 0 0 0 "">
  <740 80 740 120 "" 0 0 0 "">
  <640 70 640 120 "" 0 0 0 "">
  <640 120 740 120 "" 0 0 0 "">
  <740 -30 870 -30 "" 0 0 0 "">
  <180 160 180 190 "" 0 0 0 "">
  <180 190 210 190 "" 0 0 0 "">
  <270 190 290 190 "" 0 0 0 "">
  <290 190 320 190 "" 0 0 0 "">
  <290 190 290 210 "" 0 0 0 "">
  <510 180 510 190 "" 0 0 0 "">
  <380 190 510 190 "" 0 0 0 "">
  <510 190 510 200 "" 0 0 0 "">
  <540 230 580 230 "" 0 0 0 "">
  <490 230 490 260 "" 0 0 0 "">
  <490 260 510 260 "" 0 0 0 "">
  <510 260 510 330 "" 0 0 0 "">
  <530 360 530 390 "" 0 0 0 "">
  <510 390 530 390 "" 0 0 0 "">
  <510 390 510 410 "" 0 0 0 "">
  <540 530 670 530 "" 0 0 0 "">
  <820 500 870 500 "" 0 0 0 "">
  <820 530 840 530 "" 0 0 0 "">
  <820 500 820 530 "" 0 0 0 "">
  <180 360 230 360 "" 0 0 0 "">
  <450 360 470 360 "" 0 0 0 "">
  <230 360 290 360 "" 0 0 0 "">
  <350 360 390 360 "" 0 0 0 "">
  <470 530 480 530 "" 0 0 0 "">
  <470 360 470 530 "" 0 0 0 "">
  <470 360 480 360 "" 0 0 0 "">
  <670 530 820 530 "" 0 0 0 "">
  <870 430 870 500 "Drain3" 900 440 39 "">
  <870 -30 870 370 "" 0 0 0 "">
  <870 -30 950 -30 "" 0 0 0 "">
  <890 530 890 560 "" 0 0 0 "">
  <870 560 890 560 "" 0 0 0 "">
  <870 560 870 600 "" 0 0 0 "">
  <60 360 120 360 "" 0 0 0 "">
  <130 190 180 190 "" 0 0 0 "">
  <510 200 510 200 "Drain2" 550 200 0 "">
  <470 360 470 360 "Gate" 450 310 0 "">
</Wires>
<Diagrams>
  <Rect 1400 150 240 160 3 #c0c0c0 1 00 1 0 0.2 1 1 -0.1 0.5 1.1 1 -0.1 0.5 1.1 315 0 225 1 0 0 "" "" "">
	<"ngspice/ac.s_2_1@frequency" #0000ff 1 3 0 0 0>
  </Rect>
  <Rect 1400 -70 240 160 3 #c0c0c0 1 00 1 0 0.2 1 1 -0.1 0.5 1.1 1 -0.1 0.5 1.1 315 0 225 1 0 0 "" "" "">
	<"ngspice/ac.s_1_1@frequency" #0000ff 1 3 0 0 0>
  </Rect>
  <Rect 1700 -70 240 160 3 #c0c0c0 1 00 1 0 0.2 1 1 -0.1 0.5 1.1 1 -0.1 0.5 1.1 315 0 225 1 0 0 "" "" "">
	<"ngspice/ac.s_1_2@frequency" #0000ff 1 3 0 0 0>
  </Rect>
  <Rect 1700 160 240 160 3 #c0c0c0 1 00 1 0 0.2 1 1 -0.1 0.5 1.1 1 -0.1 0.5 1.1 315 0 225 1 0 0 "" "" "">
	<"ngspice/ac.s_2_2@frequency" #0000ff 1 3 0 0 0>
  </Rect>
</Diagrams>
<Paintings>
</Paintings>
