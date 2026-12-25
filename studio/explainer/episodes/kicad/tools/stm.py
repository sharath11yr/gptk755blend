from gen import *
s=Sch("stm32board","STM32 mini board"); D="/tmp/claude-0/s/895968274179/scratchpad/kc/work/stm/"
R0="Resistor_SMD:R_0603_1608Metric"; C0="Capacitor_SMD:C_0603_1608Metric"; SWF="Button_Switch_SMD:SW_SPST_B3U-1000P"; HF="Connector_PinHeader_2.54mm:PinHeader_1x04_P2.54mm_Vertical"
c=[0]; r=[0]
def V(kind,ref,val,x,top,fp,lid=None):   # upright part, top pin at y=top, bottom pin 7.62 lower
    s.sym(lid or "Device:"+kind,ref,val,x,round(top+3.81,3),fp=fp,rp=(x+2.2,top+2.54),vp=(x+2.2,top+5.08))
def W(*p): s.w(*p)
P3="+3.3V"
# --- power
s.txt("1  USB AND POWER",25.4,33.02)
s.sym("Connector:USB_C_Receptacle_USB2.0_16P","J1","USB-C",38.1,63.5,fp="Connector_USB:USB_C_Receptacle_GCT_USB4105-xx-A_16P_TopMnt_Horizontal",rp=(28,42.5),vp=(38,42.5))
W(("J1","A1"),(38.1,88.9)); s.pw("GND",38.1,88.9); W(("J1","SH"),(30.48,87.63),(38.1,87.63)); s.j(38.1,87.63)
s.sym("Device:Polyfuse","F1","500 mA",60.96,48.26,90,fp="Fuse:Fuse_1206_3216Metric",rp=(59.7,42),vp=(57.9,44.4)); W(("J1","A4"),("F1","1")); 
W(("F1","2"),("U2","3") if 0 else (86.36,48.26)); s.pw("+5V",73.66,48.26); s.flag(68.58,48.26,180); s.j(68.58,48.26); s.j(73.66,48.26)
V("C","C1","10u",78.74,48.26,"Capacitor_SMD:C_0805_2012Metric"); s.j(78.74,48.26); s.pw("GND",78.74,55.88)
s.sym("Regulator_Linear:AMS1117-3.3","U2","AMS1117-3.3",93.98,48.26,fp="Package_TO_SOT_SMD:SOT-223-3_TabPin2",rp=(91,40.6),vp=(88,43)); s.pw("GND",93.98,55.88)
W(("U2","2"),(127,48.26)); V("C","C2","22u",109.22,48.26,"Capacitor_Tantalum_SMD:CP_EIA-3216-18_Kemet-A","Device:C_Polarized"); s.j(109.22,48.26); s.pw("GND",109.22,55.88); s.pw(P3,118.11,48.26); s.j(118.11,48.26)
V("R","R1","1k",127,48.26,R0); s.sym("Device:LED","D1","power",127,59.69,90,fp="LED_SMD:LED_0603_1608Metric",rp=(131.5,58.5),vp=(135.5,61)); s.pw("GND",127,63.5)
for n,y in (("A5",53.34),("B5",55.88)): W(("J1",n),(58.42,y)); s.lab("CC1" if n=="A5" else "CC2",55.88,y)
for a,b,y,t in (("A7","B7",60.96,"USB_D-"),("A6","B6",66.04,"USB_D+")): W(("J1",a),(55.88,y),(66.04,y)); W(("J1",b),(55.88,y+2.54),(55.88,y)); s.j(55.88,y); s.lab(t,57.15,y)
s.nc(("J1","A8")); s.nc(("J1","B8"))
for k,(n,x) in enumerate((("CC1",71.12),("CC2",81.28))): V("R",f"R{2+k}","5.1k",x,74.93,R0); W((x,74.93),(x,72.39)); s.lab(n,x,72.39,90); s.pw("GND",x,82.55)
s.flag(48.26,88.9); W((48.26,88.9),(38.1,88.9)); s.j(38.1,88.9)
s.sym("Power_Protection:USBLC6-2SC6","U3","USBLC6-2SC6",105.41,77.47,fp="Package_TO_SOT_SMD:SOT-23-6",rp=(108,71.5),vp=(108,87.5)); s.pw("+5V",105.41,72.39); s.pw("GND",105.41,85.09)
W((90.17,77.47),("U3","1")); W((90.17,80.01),("U3","3")); s.lab("USB_D+",90.17,77.47); s.lab("USB_D-",90.17,80.01)
W(("U3","6"),(134.62,77.47)); W(("U3","4"),(134.62,80.01)); s.lab("USB_D+",125.73,77.47); s.lab("USB_D-",125.73,80.01); V("R","R4","1.5k",120.65,69.85,R0); s.j(120.65,77.47); s.pw(P3,120.65,69.85)
# --- chip
s.txt("2  THE CHIP",160.02,33.02)
s.sym("MCU_ST_STM32F1:STM32F103C8Tx","U1","STM32F103C8T6",198.12,109.22,fp="Package_QFP:LQFP-48_7x7mm_P0.5mm",rp=(186,152),vp=(204,152))
for n in "1 24 36 48 9".split(): x=s.P[("U1",n)][0]; W(("U1",n),(x,66.04))
W((193.04,66.04),(203.2,66.04)); [s.j(x,66.04) for x in (195.58,198.12,200.66)]; s.pw(P3,198.12,66.04)
for n in "23 8".split(): W(("U1",n),(s.P[("U1",n)][0],152.4))
W((198.12,152.4),(200.66,152.4)); s.pw("GND",198.12,152.4)
N={"7":"NRST","44":"BOOT0","5":"OSC_IN","6":"OSC_OUT","2":"LED","42":"SCL","43":"SDA","10":"BUTTON","30":"TX","31":"RX","32":"USB_D-","33":"USB_D+","34":"SWDIO","37":"SWCLK"}
for n,t in N.items():
    x,y=s.P[("U1",n)]; L=x<198; W(("U1",n),(x-12.7 if L else x+12.7,y)); s.lab(t,x-12.7 if L else x+2.54,y)
for p in pins(s.libs["MCU_ST_STM32F1:STM32F103C8Tx"]):
    if p[0] not in N and p[0] not in "1 24 36 48 9 23 8 35 47".split(): s.nc(("U1",p[0]))
X=[212.09+10.16*k for k in range(7)]; X=[round(x,2) for x in X]
for k,(x,v) in enumerate(zip(X,["100n"]*4+["4.7u","100n","1u"])): V("C",f"C{3+k}",v,x,45.72,C0); 
W((X[0],45.72),(X[-1],45.72)); W((X[0],53.34),(X[-1],53.34)); [ (s.j(x,45.72),s.j(x,53.34)) for x in X[1:-1]]; s.pw(P3,X[3],45.72); s.pw("GND",X[3],53.34)
# --- reset, boot, crystal, lamp, button
s.txt("3  RESET",25.4,109.22); s.sym("Switch:SW_Push","SW1","reset",45.72,119.38,fp=SWF,rp=(43,112.5),vp=(43,114.8)); W(("SW1","1"),(40.64,127)); s.pw("GND",40.64,127); V("C","C10","100n",58.42,119.38,C0); W(("SW1","2"),(67.31,119.38)); s.j(58.42,119.38); s.lab("NRST",60.96,119.38); s.pw("GND",58.42,127)
s.txt("4  START MODE",78.74,109.22); s.sym("Switch:SW_Push","SW2","boot",96.52,119.38,fp=SWF,rp=(94,112.5),vp=(94,114.8)); W(("SW2","1"),(88.9,119.38)); s.pw(P3,88.9,119.38); V("R","R5","10k",109.22,119.38,R0); W(("SW2","2"),(119.38,119.38)); s.j(109.22,119.38); s.lab("BOOT0",111.76,119.38); s.pw("GND",109.22,127)
s.txt("5  CLOCK",25.4,142.24); s.sym("Device:Crystal_GND24","Y1","8 MHz",50.8,152.4,fp="Crystal:Crystal_SMD_3225-4Pin_3.2x2.5mm",rp=(48,145.5),vp=(54,145.5)); 
V("C","C11","18p",40.64,152.4,C0); V("C","C12","18p",60.96,152.4,C0); W((30.48,152.4),("Y1","1")); W(("Y1","3"),(72.39,152.4)); s.j(40.64,152.4); s.j(60.96,152.4); s.lab("OSC_IN",30.48,152.4); s.lab("OSC_OUT",62.23,152.4)
W((40.64,160.02),(60.96,160.02)); W(("Y1","2"),(50.8,160.02)); s.j(50.8,160.02); s.pw("GND",50.8,160.02)
s.txt("6  LAMP",85.09,142.24); s.pw(P3,91.44,148.59); V("R","R6","1k",91.44,148.59,R0); s.sym("Device:LED","D2","user",91.44,160.02,90,fp="LED_SMD:LED_0603_1608Metric",rp=(95.5,158.8),vp=(99,161.3)); W(("D2","1"),(91.44,166.37),(100.33,166.37)); s.lab("LED",93.98,166.37)
s.txt("7  BUTTON",113.03,142.24); s.sym("Switch:SW_Push","SW3","user",123.19,152.4,fp=SWF,rp=(121,145.5),vp=(121,147.8)); W(("SW3","1"),(118.11,157.48)); s.pw("GND",118.11,157.48); W(("SW3","2"),(138.43,152.4)); s.lab("BUTTON",129.54,152.4)
# --- plugs
s.txt("8  PLUGS",240.03,73.66)
for j,v,y,a in (("J2","SWD",83.82,["3","SWDIO","G","SWCLK"]),("J3","I2C",109.22,["3","G","SCL","SDA"]),("J4","UART",139.7,["3","G","TX","RX"])):
    s.sym("Connector_Generic:Conn_01x04",j,v,269.24,y,fp=HF,rp=(267,y-5.2),vp=(272.5,y+1.5))
    for i,t in enumerate(a):
        px,py=s.P[(j,str(i+1))]
        if t=="3": W((px,py),(px-5.08,py)); s.pw(P3,px-5.08,py)
        elif t=="G": W((px,py),(px-3.81,py)); s.pw("GND",px-3.81,py,270)
        else: W((px,py),(px-15.24 if j!="J3" else (px-17.78 if t=="SCL" else px-25.4),py)); s.lab(t,px-10.16,py)
V("R","R7","4.7k",246.38,104.14,R0); V("R","R8","4.7k",238.76,106.68,R0); s.pw(P3,246.38,104.14); s.pw(P3,238.76,106.68)
s.save(D+"stm32board.kicad_sch"); open(D+"stm32board.kicad_pro","w").write('{"meta":{"filename":"stm32board.kicad_pro","version":3}}')
