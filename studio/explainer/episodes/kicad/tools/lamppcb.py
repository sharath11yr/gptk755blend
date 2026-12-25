from pcb import *; from route import *
D="/tmp/claude-0/s/895968274179/scratchpad/kc/work/lamp"; W,H=40,24
PL={"J1":(5,10.7,0),"SW1":(11.5,6.2,0),"R1":(15.2,18.4,0),"D1":(33,13.27,90)}
b,F,N=build(D,"lamp",(W,H),PL,{})
for t,x,y,z in (("+5V",8.3,10.7,.9),("GND",8.3,13.24,.9),("MY FIRST BOARD",29,3,1.2)): text(b,t,x,y,z)
b.Save(D+"/place.kicad_pcb")
route(b,F,N,W,H,{"GND"},{},default=.5); G=N["GND"]; zone(b,G,p.B_Cu,W,H); zone(b,G,p.F_Cu,W,H); f=D+"/lamp.kicad_pcb"; b.Save(f)
b=p.LoadBoard(f); p.ZONE_FILLER(b).Fill(b.Zones()); b.Save(f)
