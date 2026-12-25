from gen import *
s=Sch("lamp","My first board: a lamp"); D="/tmp/claude-0/s/895968274179/scratchpad/kc/work/lamp/"
s.sym("Connector:Conn_01x02_Pin","J1","5 V in",96.52,86.36,fp="Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical",rp=(94,81.5),vp=(94,93.5))
s.sym("Switch:SW_Push","SW1","SW_Push",124.46,86.36,fp="Button_Switch_THT:SW_PUSH_6mm",rp=(122,79),vp=(120.5,81.3))
s.sym("Device:R","R1","330",142.24,86.36,90,fp="Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal",rp=(140.5,81.3),vp=(140.5,83.6))
s.sym("Device:LED","D1","LED",160.02,99.06,90,fp="LED_THT:LED_D5.0mm",rp=(166,97.8),vp=(166.5,100.4))
s.pw("+5V",109.22,81.28); s.pw("GND",109.22,111.76); s.pw("GND",160.02,111.76)
s.flag(114.3,81.28) if 0 else None
s.w(("J1","1"),(109.22,86.36),("SW1","1")); s.w((109.22,81.28),(109.22,86.36)); s.j(109.22,86.36)
s.w(("J1","2"),(109.22,88.9),(109.22,111.76)); s.w(("SW1","2"),("R1","1")); s.w(("R1","2"),(160.02,86.36),("D1","2")); s.w(("D1","1"),(160.02,111.76))
s.flag(104.14,86.36); s.flag(104.14,104.14); s.w((104.14,104.14),(109.22,104.14)); s.j(104.14,86.36); s.j(109.22,104.14)
s.txt("5 V  ->  button  ->  330 ohm  ->  lamp  ->  GND",96.52,71.12,2.5)
print(s.P); s.save(D+"lamp.kicad_sch")
open(D+"lamp.kicad_pro","w").write('{"meta":{"filename":"lamp.kicad_pro","version":3}}')
