from pcb import *
D="/tmp/claude-0/s/895968274179/scratchpad/kc/work/stm"; W,H=58,40
PL={"J1":(4.2,20,270),"F1":(12.2,9.2,90),"C1":(16.4,9.2,90),"U2":(22.5,7.6,0),"C2":(28.9,7.6,90),"R1":(50.2,3.6,0),"D1":(46.6,3.6,180),
"R2":(11.6,15.2,0),"R3":(11.6,25.4,0),"U3":(15.4,20,0),"R4":(19.6,16.4,90),
"U1":(33,21,0),"C3":(26.4,13.6,90),"C4":(37.4,28.9,0),"C5":(40.4,17.0,90),"C6":(30.2,14.6,0),"C7":(33.8,13.0,0),"C8":(25.6,23.4,90),"C9":(23.6,23.4,90),
"Y1":(22.6,19.2,90),"C11":(19.6,20.4,90),"C12":(22.6,15.6,0),"SW1":(14,35,0),"C10":(20.5,35,90),"SW2":(28.5,35,0),"R5":(34.6,35.2,90),"SW3":(41.5,35,0),"R6":(20.2,28.8,0),"D2":(16.2,28.8,180),
"J2":(54.4,7,0),"J3":(46.4,21.6,0),"J4":(54.4,22,0),"R7":(42.6,23.6,90),"R8":(42.6,27.6,90),"holes":[(4,4),(54,36.2),(4,36)]}
b,F,N=build(D,"stm32board",(W,H),PL,{})
for r,(x,y,a) in {"C8":(25.6,25.7,0),"C9":(23.2,25.7,0),"Y1":(25.4,17.0,0)}.items(): q=F[r].Reference(); q.SetPosition(p.VECTOR2I(MM(x),MM(y))); q.SetTextAngleDegrees(a); q.SetKeepUpright(True)
for j,x,y,l in (("J2",51.7,7,"3V3 DIO GND CLK"),("J3",49.2,21.6,"3V3 GND SCL SDA"),("J4",51.7,22,"3V3 GND TX RX")):
    for i,t in enumerate(l.split()): text(b,t,x,y+2.54*i,.8)
for t,x,y,z in (("SWD",51.7,5.35,.9),("I2C",46.4,18.4,1),("UART",54.4,18.7,1),("RESET",14,37.6,.9),("BOOT",28.5,37.6,.9),("USER",41.5,37.6,.9),("STM32 mini board",40.2,7.4,1.3),("USB 5 V",5,13.4,.9)): text(b,t,x,y,z)
for r,(x,y) in {"J2":(57,4.6),"J3":(43.8,20),"J4":(57,19.8),"D1":(46.6,2.0)}.items(): F[r].Reference().SetPosition(p.VECTOR2I(MM(x),MM(y)))
text(b,"rev 1.0   3.3 V logic!",29,20,1.6,p.B_SilkS,0,True)
if __name__=="__main__":
    b.Save(D+"/place.kicad_pcb")
    from route import *
    G=N['GND']; stitch(b,G,W,H,fill=False)
    route(b,F,N,W,H,{"GND"},{"+3.3V":.35,"+5V":.5,"Net-(J1-VBUS-PadA4)":.3})
    stitch(b,G,W,H,pads=False); zs=[zone(b,G,l,W,H) for l in (p.F_Cu,p.B_Cu)]
    b.Save(D+"/stm32board.kicad_pcb"); b=p.LoadBoard(D+"/stm32board.kicad_pcb"); p.ZONE_FILLER(b).Fill(b.Zones()); b.Save(D+"/stm32board.kicad_pcb")
