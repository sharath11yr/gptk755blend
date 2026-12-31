from lesson import *
L = Lesson(__file__, "gal", "models", {})
SG = [[1,0,2.4],[2,2.4,10.2],[1,10.2,12.4],[2,12.4,20.2],[1,20.2,22.4],[2,22.4,23.4],[0,23.4,24],[2,24,26.7],[1,30.2,32.4],[2,32.4,40]]
G = [F("hall", tk=JOBS, seg=SG, u=8, ev=[[0,6,9]]), F("track", tk=JOBS, seg=SG, end=40, step=10, u=33, ev=[[0,23.3,"button"]], red=[[0,5,12]]), F("rooms", who=[["Lamp","red",3],["Sensor","bin",2],["Screen","oct",1]], st=[["","blocked,running,ready"]]),
 F("swap", u=1.4), F("swap", u=5), F("tube", seq="21,22,-,23,24", u=4.5), F("tube", n=3, seq="21,22,23,24", u=3.9), F("keyroom", who=[["A","bin",1],["B","oct",1]], hold=0, val="6", wait="1"), F("keyroom", who=[["Low","bin",1],["Mid","oct",2],["High","red",3]], hold=0, hi=1, li=0, lift=2, wait="2", thing="data"),
 F("dead"), F("shelf", sh=[[5,""],[4,""],[3,"Lamp"],[2,"Sensor"],[1,"Screen,Radio"],[0,"Idle"]], c={"Lamp":"red","Sensor":"bin","Screen":"oct","Radio":"dec","Idle":"soft"}, u=2), F("ram", tk=[["Lamp","red",512,200,"512 B"],["Sensor","bin",512,300,"512 B"],["Screen","oct",1024,1200,"1024 B"]]), F("race", u=5.5), F("flags", on="101", nm="Wifi,sensor,clock", want="111")]
for i, g in enumerate(G): L.scene(f"g{i:02}", "", S(g), "Look at this model now, and look at it for a little while longer.")
L.save()
