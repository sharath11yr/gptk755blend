from lesson import *
L = Lesson(__file__, "gal2", "insides", {})
P = [["x1 = 5","x1",5],["x2 = 7","x2",7],["x3 = x1 + x2","x3",12,5,"+",7],["x3 = x3 - 1","x3",11,12,"-",1]]
FR = [["L1","64 kB","1.7 ns"],["L2","512 kB","4 ns"],["L3","2 MB","15 ns"],["RAM","4 GB","100 ns"],["card","64 GB","0.5 ms"]]
G = [F("city", y=1.0, s=0.95, ld=0.1, rx=-0.45), F("city", y=1.0, s=0.95, show="c0,k0,l3,mem", ld=0.15, rx=-0.3, rt=[[["c0","l3","mem"],"dec"]]), F("city", y=1.0, s=0.95, map="rp1", rx=-0.3, rt=[[["pcie","gpio"],"dec"]]), F("core1", y=1.2, s=1.0, prog=P, reg=[["x1",0],["x2",0],["x3",0]], u=2.6), F("pipe", y=1.0, st=["fetch","decode","do","store"], lanes=1), F("pipe", y=1.0, st=["fetch","decode","rename","wait","do","done"], lanes=4, bub=7),
 F("far", y=1.0, rows=FR, to=3), F("pages", y=1.0, s=0.9), F("sdopen", y=1.0, rx=-0.9, ry=0.1, v=1, run=1), F("nand", y=1.0, rx=0.3, ry=-0.4, lit=4), F("pairs", y=1.0, rx=0.2, ry=-0.2), F("steps", y=1.4, v=[2,4,1,0,3,2,4], nm=["-2","-1","0","1","2"], bits=["a","b","c","d","e","f","g"]),
 F("diff", y=0.8, nz=1), F("radio", y=1.2, md="bits"), F("pcie", y=1.0), F("screen", y=1.6, u=0.6), F("screen", y=1.6, mode="tiles", u=0.6), F("tri", y=1.2, fill=0.8), F("sens", y=0.8, s=0.9), F("house", y=0.9, go=2), F("sched", y=1.2), F("heat", y=1.2, t=78, sp=1), F("bench", y=1.0, act=1, flow="11", wires=[[11,-2,1,"dec"],[6,2.6,1.6,"oct"]], parts=[["led",-1,0.7,1],["res",-2,0.7],["btn",1,0,1],["bme",2.6,-0.9,1],["servo",-2.4,-1,40]], hd="11,6")]
G = [G[i] for i in (1, 2, 12, 13, 19, 20, 22)]
for i, g in enumerate(G): L.scene(f"g{i:02}", "", S(g), "Look at this model now, and look at it for a little while longer.")
L.save()
