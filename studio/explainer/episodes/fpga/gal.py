from lesson import *
L = Lesson(__file__, "gal", "models", {})
W="Look at this model now."
xor6="".join(str(bin(i).count("1")&1) for i in range(64))
heart=["00000000000","01100000110","11110001111","11111011111","11111111111","01111111110","00111111100","00011111000","00001110000","00000100000"]
G=[F("die",y=1.4,s=0.72),F("die",y=1.4,s=0.72,show="B",grid=1,names=1),F("die",y=1.4,s=0.72,pulse=1,dim=0.6,show="U"),F("die",y=1.4,s=0.72,cfg=0.5),
 F("arty",y=1.2,s=0.98,led="1010",rgb=["r","g","b","y"],btn=1,done=1,hp="chip,osc"),F("pkg",y=1.2,v=1,rx=-1.0,ry=0.0,s=0.95),F("wafer",y=1.2,v=1),F("metal",y=0.8,v=1,ry=0.4,s=0.9,run=1),
 F("lut",y=1.6,n=2,init="0001",a=3,ad=1),F("lut",y=1.6,n=4,init="0110100110010110",a=11,h=6,w=8),F("lut",y=1.6,n=6,init=xor6,a=37,h=6,w=10),F("sram",y=1.4,v=1,wl=1,d=1),
 F("ff",y=2.0,d="0110"),F("slice",y=1.3,s=0.95,names=1,cy=3,clk=1,run=1,mux=1),F("fab",y=1.2,s=0.85,mem=[4],use=[[1,3],[3,1]],ways=[[[[1,3],[3,3],[3,1]],"dec"]]),F("sbox",y=1.2,s=0.9,on=[[1,2]]),
 F("carry",y=1,a=11,b=6,u=3),F("bram",y=1.2,s=1.0,rows=heart,a=4,on=1),F("bram",y=1.2,s=1.0,rows=heart,a=4,on=0,pic=1,cc=["red"]),F("dsp",y=1.2,u=0.6,acc=1),
 F("pin",y=1.2,out="1",s=0.95),F("pin",y=1.2,out="z",inn=1,pull=1,s=0.95),F("pll",y=1.4),F("hill",y=1.4,v=0),
 F("path",y=1.6,segs=[["FF",0.5,"bin"],["~wire",0.9,"soft"],["LUT",0.1,"oct"],["~wire",1.2,"soft"],["LUT",0.1,"oct"]],per=10,max=10,u=1.0,slack=1),F("gate",y=1.4,g="xor",i="10",s=1.5),F("fet",y=1.4,on=1),F("waves",y=3,rows=[["clk","0101010101010101","oct"],["Q","0011110000111100","dec"]],u=0.7)]
for i,g in enumerate(G): L.scene(f"g{i}","",S(g),W)
L.save()
