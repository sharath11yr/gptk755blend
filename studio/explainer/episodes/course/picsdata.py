"""What stands in which scene (see pics.py)"""
from pics import VIS
d = lambda m, **k: (m, k)
mv = lambda *a: dict(k=[list(x) for x in a])
VIS[31] = dict(
  three=("cols", [d("diode"), d("diode", bad=1), "diode"]),
  ex3=("head", ["phone", "usb"]),
  d2=("cols", [d("battery", v=.3), "factory", d("diode", lit=1)]))
VIS[32] = dict(
  design=("side", [d("zen", s=1.25), "res"]),
  real=("side", [d("zen", s=1.5), d("scope", tr=[["sin", "dec", .8, 0]])]),
  ex3=("cols", [d("zen", t="3.3"), d("zen", t="5.1"), d("zen", t="12")]),
  d2=("side", ["phone", d("res", hot=1, at="0.1"), d("zen", hot=1, at="0.2")]))
VIS[33] = dict(
  three=("cols", [d("diode", lit=.2), d("diode", lit=1), "tran"]),
  price=("head", ["diode", d("diode", bad=1)]),
  ex3=("cols", [d("trans", hot=.8), "diode"]),
  d2=("cols", [d("meter", v=.6, dg=2), d("meter", v=.2, dg=2), d("meter", v=0, dg=2)]))
VIS[35] = dict(three=("cols", [d("panel", nx=1, ny=1, s=.7), d("panel", nx=10, ny=6), "house"]))
VIS[36] = dict(
  tune=("cols", [d("radio", y=3.1, v=.05), d("radio", y=3.1, v=.4), d("radio", y=3.1, v=.95)], dict(drop=1)),
  ex2=("cols", [d("disc", c="#b03030"), d("disc", c="red"), d("disc", c="#5a6cff")], dict(drop=1)),
  d2=("side", ["lamp", d("laser", at="0.2", s=.9)]))
sc = lambda w, c="dec", h=.8, fl=.25, **k: d("scope", tr=[[w, c, h, fl]], **k)
wv = lambda w, c="dec", **k: d("wave", w=w, c=c, L=4.4, H=1.5, n=2, **k)
VIS[37] = dict(
  six=("side", [d("diode", s=1.5)]),
  two=("head", ["warn", d("meter", v=.93, dg=2)]),
  heat=("cols", [d("diode", hot=0, lit=.3), d("diode", lit=1), d("diode", bad=1)]),
  d2=("cols", ["diode", "scope", d("diode", bad=1)]))
VIS[38] = dict(where=("cols", ["flame", "charger", "radio", d("trafo", on=.6)]))
VIS[39] = dict(calc=("cols", [wv("full", a=.5), wv("full", a=.75), wv("full")], dict(lab=1)))
VIS[40] = dict(calc=("cols", [wv("full", a=.5), wv("full", a=.75), wv("full")], dict(lab=1)))
VIS[41] = dict(
  rms=("cols", [wv("half"), wv("full")], dict(lab=1)),
  rip=("cols", [wv("half"), wv("full")], dict(lab=1)),
  tuf=("cols", [d("trafo", s=1.05), d("trafo", s=.85), d("trafo", s=.75)]),
  all=("head", [wv("half", s=.7), wv("full", s=.7), wv("full", s=.7)]),
  ex3=("cols", [d("meter", v=5.02, dg=2), d("meter", v=.03, dg=2), "phone"]),
  d2=("cols", ["socket", "laptop", "flame"]))
VIS[42] = dict(calc=("cols", [d("cap", v=.9, s=.8), d("cap", v=.5, s=.6), d("cap", v=.5, s=1.1)], dict(lab=1)))
VIS[43] = dict(
  two=("cols", ["coil", "cap"], dict(lab=1)),
  calc=("cols", [d("coil", s=.6), "coil", "coil"], dict(lab=1)),
  ex1=("cols", [d("coil", s=1.2, core=1), d("coil", s=.35)], dict(lab=1)))
VIS[44] = dict(way=("cols", [wv("sin"), "diode", d("meter", v=5.0)]))
VIS[47] = dict(
  name=("cols", [d("tran", t="7805"), d("tran", t="7812"), d("tran", t="7912")], dict(lab=1)),
  heat=("cols", [d("tran", t="7805", hot=.2), d("tran", t="7805", hot=.55), d("tran", t="7805", hot=1)], dict(lab=1)))
VIS[48] = dict(
  plan=("side", [d("lamp"), "tran", "trafo"]),
  worst=("cols", [d("socket"), d("socket"), d("tran", hot=.9)], dict(lab=1)))
VIS[49] = dict(calc=("cols", [d("trafo", s=.7), d("trafo", s=.85), "trafo"], dict(lab=1)))
VIS[50] = dict(
  fast=("cols", [d("coil", s=1.25, core=1), d("coil", s=.6), d("coil", s=.25)], dict(lab=1)),
  cmp=("head", [d("tran", hot=.9), "charger"]))
VIS[51] = dict(
  coil=("cols", [d("coil", s=.7), d("coil", s=1.1), d("coil", s=.7, v=1)], dict(lab=1)),
  loss=("cols", [d("diode", lit=1), "tran", "lamp", d("tran", hot=1)]))
VIS[52] = dict(three=("cols", ["phone", "radio", "fan"], dict(lab=1)))
VIS[53] = dict(
  three=("cols", [d("chop", d=.33, s=.5), d("chop", d=.5, s=.5), d("chop", d=.67, s=.5)], dict(lab=1)),
  cmp=("head", ["chip", "battery", "speaker"]))
VIS[54] = dict(
  s2=("cols", [d("trafo", s=1.2), d("charger", s=.8), d("charger", s=.55)], dict(lab=1)),
  ratio=("side", ["trafo", "diode", "tran"]),
  ctl=("cols", [d("chop", d=.39, s=.5), d("chop", d=.25, s=.5), d("chop", d=.22, s=.5)], dict(lab=1)),
  ex2=("cols", [d("phone", v=.2), d("phone", v=.5), "laptop"], dict(lab=1)))
VIS[55] = dict(
  fc=("side", ["ccap", "res"]),
  three=("cols", ["speaker", "thermo", "radio"], dict(lab=1)))
VIS[56] = dict(three=("cols", ["mic", "headphones", "speaker"], dict(lab=1)))
VIS[57] = dict(
  intn=("side", [d("scope", tr=[["chop", "dec", .7, .5]]), "ccap"]),
  sum=("head", ["cap", "ccap"]))
VIS[58] = dict(
  rlf=("cols", ["ccap", "coil", "res"], dict(lab=1)),
  form=("side", ["coil", "ccap", "radio"]))
VIS[59] = dict(
  cmp=("cols", [d("diode", r=[0, 0, -1.57]), d("diode", r=[0, 0, 1.57]), d("diode", r=[0, 3.14, 0]), "diode"], dict(lab=1)),
  num=("cols", [wv("sin", a=.3), wv("sin", a=.6), wv("sin")], dict(lab=1)),
  rval=("cols", [d("res", hot=1, bd="nkka"), d("res", bd="nkya"), d("res", bd="nkra")]))
VIS[60] = dict(three=("cols", [d("battery", v=.2), d("battery", v=.4), d("battery", v=.6), d("battery", v=1)], dict(lab=1)))
VIS[61] = dict(
  three=("cols", [wv("sin", a=.3), wv("sin", a=.6), wv("sin")], dict(lab=1)),
  cmpr=("head", ["diode", "ccap"]))
VIS[62] = dict(
  plan=("cols", ["diode", "ccap"]),
  p5=("side", ["mic", "ccap", "speaker"]),
  d1=("side", ["diode", d("meter", v=.7)]))
VIS[63] = dict(
  hook=("side", ["ear", "mic", "guitar"]),
  idea=("cols", [d("speaker", v=.2, s=.5), d("speaker", v=.5, s=.75), d("speaker", v=1)], dict(lab=1)),
  pairs=("cols", [d("speaker", v=1), d("speaker", v=.6, s=.8), d("speaker", v=.3, s=.6)], dict(lab=1)),
  mix=("cols", [d("speaker", v=.5, s=.7), d("speaker", v=.3, s=.5), d("speaker", v=1), d("speaker", v=.1, s=.35)], dict(lab=1)),
  form=("side", ["mic", "speaker"]),
  three=("cols", [wv("sin"), wv("sin", a=.71), wv("sin", a=.12), wv("sin", a=.03)], dict(lab=1)),
  ex2=("cols", [d("speaker", v=1, s=1.1), d("speaker", v=.5, s=.9), d("speaker", v=.1, s=.7)], dict(lab=1)),
  d1=("side", ["speaker", d("ear", at="0")]))
T_ = lambda v, **k: d("thermo", v=v, **k)
ME = lambda v, **k: d("meter", v=v, **k)
CU = dict(lab=1)
def sp(*vs): return [d("speaker", v=v, s=round(.55 + .45 * v, 2)) for v in vs]
def ws(*vs, w="sin"): return [wv(w, a=v) for v in vs]
VIS[64] = dict(
  idea=("cols", ["water", "trans"]),
  relay=("cols", ["coil", "lamp", "trans"], CU),
  ex1=("head", ["mic", None, "trans", None, "ear"]))
VIS[65] = dict(
  dope=("head", ["factory", "trans", "battery"]),
  thin=("cols", [d("trans", s=1.1), d("trans", s=.85), d("trans", s=.6)], CU),
  much=("cols", [ME(.60, dg=2), ME(.66, dg=2), ME(.72, dg=2)], CU),
  ex1=("cols", [d("car", s=.9), d("tower", s=.9), d("chip", s=.9)], CU),
  d1=("head", ["trans", d("trans", hot=.8, r=[0, 3.14, 0])]))
VIS[66] = dict(sign=("head", [d("trans", t="NPN"), d("trans", t="PNP")]), d1=("head", [d("trans", t="NPN"), d("trans", t="PNP")]))
VIS[67] = dict(
  beta=("cols", [d("trans", s=.8), d("trans", s=.95), d("trans", s=1.1)], CU),
  alpha=("cols", ["trans", "trans", "trans"], CU),
  conv=("cols", [d("trans", s=.8), d("trans", s=.95), d("trans", s=1.1)], CU),
  back=("cols", [d("trans", s=.8), d("trans", s=.95), d("trans", s=1.1)], CU),
  ex=("cols", [d("trans", t="1"), d("trans", t="2"), d("trans", t="3")], CU),
  spread=("cols", [T_(.15), T_(.45), T_(.9)], CU),
  ex2=("side", [ME(234, dg=0, u=""), "trans"]))
VIS[68] = dict(
  tap=("cols", [d("tank", **{"in": 0}, out=0, v=.1), d("tank", **{"in": .4}, out=.4, v=.4), d("tank", **{"in": 1}, out=1, v=.9)]),
  jun=("cols", [d("trans", s=.8), d("trans", hot=.3, s=.8), d("trans", hot=.7, s=.8), d("trans", s=.8, r=[0, 3.14, 0])], CU),
  test=("cols", [d("res", bd="nkra"), d("res", bd="okra"), d("res", bd="yvna")], CU),
  ex1=("cols", [d("led", v=1, c="bin"), d("led", v=0, c="bin")], CU),
  ex2=("cols", ["tran", d("tran", hot=1), d("tran", hot=.1)], CU))
VIS[69] = dict(ro=("cols", [d("trans"), d("trans", hot=.3), d("trans", hot=.7)], CU), ex2=("cols", [T_(.1), T_(.4), T_(.95)], CU))
VIS[70] = dict(
  three=("cols", ["led", "coil", "lamp"], CU),
  ex1=("head", ["chip", None, "trans", None, "coil", None, "flame"]),
  d1=("head", ["coil", "trans"]))
VIS[71] = dict(num=("cols", ws(1, .4, .9), CU), ex1=("cols", [d("speaker", v=0), d("speaker", v=1)], CU))
VIS[72] = dict(
  three=("cols", ["trans", d("trans", hot=.4), d("trans", hot=.9)], CU),
  b=("cols", [T_(.35), T_(.85), "trans"], CU),
  leak=("cols", [T_(.3), T_(.6), T_(.95)], CU),
  loop=("add", [d("flame", x=-1.8, y=2.3, s=.75)]),
  how=("cols", [d("trans", hot=1), d("trans", hot=.55), d("trans", hot=.2), "trans"], CU),
  s=("cols", [d("trans", hot=1), d("trans", hot=.3), "trans"], CU),
  ex1=("head", ["trans", "trans", d("trans", hot=.9), None]),
  ex2=("head", [T_(.35), d("sun")]),
  d1=("head", ["flame", wv("sin", s=.8)]))
VIS[73] = dict(
  three=("cols", [d("battery", v=1), d("battery", v=.75), d("battery", v=.42)], CU),
  back=("cols", [d("res", bd="ngyg"), d("res", bd="gbyg"), d("res", bd="rvgg")], CU),
  heat=("cols", [T_(.1), T_(.4), T_(.8)], CU),
  ex2=("side", ["radio", "drill"]),
  d1=("cols", ["speaker", "lamp", "laptop"], CU))
VIS[74] = dict(
  loop=("add", [d("trans", x=0, y=2.6, s=.6)]),
  three=("cols", [d("battery", v=1), d("battery", v=.75), d("battery", v=.42)], CU),
  never=("cols", [d("res", bd="nkgg"), d("res", bd="eeog"), d("res", bd="nkrg")], CU),
  ex1=("head", ["tower", None, "trans", None, "tv"]),
  ex2=("cols", ["chip", d("led", v=1), d("led", v=.1)]))
VIS[75] = dict(
  three=("cols", [d("battery", v=1), d("battery", v=.75), d("battery", v=.42)], CU),
  test2=("cols", [d("trans", s=.75), d("trans", s=.95), d("trans", s=1.1)], CU),
  rule=("cols", [d("res", bd="yvrg"), d("res", bd="nkog"), d("res", bd="rrrg")], CU),
  ex1=("cols", [T_(.05), T_(.15), T_(.9)], CU),
  d1=("cols", ["res", "battery", d("res", s=.8)], CU))
VIS[76] = dict(
  three=("cols", [d("battery", v=1), d("battery", v=.75), d("battery", v=.42)], CU),
  test=("head", [None, "res", d("res", hot=.3), "battery", "trans"]),
  firm=("cols", [d("res", s=.7), d("res", s=.95), d("res", hot=.8)], CU),
  heat=("cols", [d("trans", hot=1), d("trans", hot=.5), "trans"], CU),
  ex1=("head", ["mic", None, "trans", None, "coil"]),
  ex2=("cols", [d("battery", v=1), d("battery", v=.6), d("battery", v=.2)], CU),
  d1=("cols", [d("trans", s=1.1), d("trans", s=.95), d("trans", s=.75)], CU))
VIS[77] = dict(
  hook=("cols", [d("diode"), d("tran", hot=1)]),
  why=("cols", [d("trans"), d("tran", hot=.3), d("tran", hot=1)], CU),
  track=("cols", [T_(.3), T_(.6), T_(.95)], CU),
  ntc=("cols", [T_(.1), T_(.4), T_(.8)], CU),
  ex1=("side", [d("speaker"), d("reg", sink=1, s=1.2, t="NPN")]),
  ex2=("head", ["ear", "trans", "chip", "speaker"]),
  d1=("cols", ["trans", "speaker", "chip"], CU))
VIS[78] = dict(
  plan=("side", ["battery", "trans", "meter"]),
  p3=("cols", [d("res", bd="yvgg"), d("res", bd="nkrg"), "trans"]),
  p6=("head", [None, d("heart"), d("heart", v=0), d("heart", v=0), d("heart", v=0)]),
  ex1=("side", ["radio", ME(5.2)]),
  d1=("cols", [ME(.60, dg=2), ME(.65, dg=2), ME(.70, dg=2)], CU))
VIS[79] = dict(
  much=("cols", ws(.08, .45, 1), CU),
  rc=("cols", [d("res", bd="nkrg", s=.7), d("res", bd="rrrg", s=.9), d("res", bd="oorg", s=1.1)], CU),
  ex1=("cols", [d("car", s=.9), d("speaker"), d("house")], CU),
  ex2=("cols", sp(.15, .6, 1), CU),
  d1=("cols", ["mic", "battery", "flame"], CU))
VIS[80] = dict(
  x=("cols", [d("chop", d=0, s=.45), d("res", s=.8, bd="oonk"), d("res", s=.5), d("chop", d=1, s=.45)], CU),
  size=("cols", [d("cap", s=1.1), d("cap", s=.8), d("ccap", s=.8), d("ccap", s=.5)], CU),
  dir=("side", ["ccap", "cap"]),
  ex1=("cols", ["battery", "tv", d("scope", tr=[["chop", "hex", .7, .5]])], CU),
  ex2=("cols", [d("cap", s=.55), d("cap", s=.85), d("cap", s=1.15)], CU))
VIS[81] = dict(
  hook=("head", [d("speaker", v=.1, s=.6), d("speaker", v=1)]),
  two=("cols", ["flame", wv("sin")], CU),
  size=("cols", [d("cap", s=.5), d("cap", s=.7), d("cap", s=.9), d("cap", s=1.1)], CU),
  half=("cols", [d("res", s=.3), d("res", s=.55), d("res", s=.75), d("res", s=1)], CU),
  ex1=("cols", [d("cap", s=1.1), d("cap", s=.7), d("cap", s=.45)], CU),
  ex2=("cols", [d("cap", v=1), d("cap", v=.1, open=1), d("cap", v=.02, open=1), d("radio", on=0)], CU))
VIS[82] = dict(
  re=("cols", [d("res", s=1.1), d("res", s=.85), d("res", s=.65), d("res", s=.4)], CU),
  gain=("side", ["trans", "res"]),
  three=("cols", ["trans", d("trans", s=.8), d("trans", hot=.5)], CU),
  ex1=("cols", ["laptop", "ear", "headphones"], CU),
  ex2=("cols", sp(.1, .45, 1), CU),
  d1=("cols", [wv("sin", a=.1), wv("sin"), "battery", wv("dc", a=.02)], CU))
R3 = lambda *a: [d("res", s=x) for x in a]
C3 = lambda *a: [d("ccap", s=x) for x in a]
B3 = lambda *a: [d("battery", v=x) for x in a]
Q3 = lambda *a: [d("trans", hot=x) for x in a]
VIS[83] = dict(
  same=("head", ["trans", "trans"]),
  gm=("cols", ws(.15, .6, -.6), CU),
  three=("cols", [d("trans", s=1.1), d("trans", s=.9), d("trans", s=.65)], CU),
  src=("cols", sp(1, .8, .5, .1), CU),
  exam=("side", ["trans", "res"]),
  ex1=("cols", ["clock", "chip", d("chip", n=8)], CU),
  ex2=("cols", B3(.1, .5, 1), CU),
  d1=("head", ["trans", "trans"]))
VIS[84] = dict(
  hook=("side", [d("chip", s=1.6)]),
  box=("side", [d("chip"), "meter"]),
  m1=("side", ["trans", ME(.22, dg=2, u="µA")]),
  m2=("side", ["trans", ME(30, dg=0, u="µA")]),
  dic=("side", ["trans", "chip"]),
  three=("cols", [d("trans", t="547A"), d("trans", t="547B"), d("trans", t="547C")], CU),
  exact=("side", ["scope", "trans"]),
  ex1=("side", ["tower", "chip"]),
  ex2=("side", [ME(327, dg=0, u=""), "trans"]),
  d1=("head", [wv("dc", a=.5), wv("sin", a=.5)]))
VIS[85] = dict(
  name=("cols", [d("trans", t="CE"), d("trans", t="CB"), d("trans", t="CC")], CU),
  card=("side", ["trans", d("speaker", v=1)]),
  load=("cols", sp(1, .95, .8, .3), CU),
  swing=("cols", ws(1, .85, .35), CU),
  ex1=("side", ["coil", "trans"]),
  ex2=("cols", ["tower", "trans", "ear"], CU),
  d1=("cols", [wv("sin", a=-.4), wv("sin", a=.7), wv("sin", a=-1)], CU))
VIS[86] = dict(
  card=("head", ["trans", "trans"]),
  use=("cols", ["tower", "tv", "radio"], CU),
  fast=("cols", [d("ccap", s=1.2), d("ccap", s=.4)], CU),
  three=("cols", Q3(0, .3, .7), CU),
  ex1=("cols", [d("disc", c2="#22262c"), d("coil", s=.6)], CU),
  ex2=("cols", [d("disc"), d("disc", c="#802020"), d("disc", c="#401010")], CU),
  d1=("head", ["mic", "speaker"]))
VIS[87] = dict(
  prob=("cols", [*sp(1, .5, .15), d("headphones", s=.8)], CU),
  card=("head", ["trans", "trans"]),
  gain=("cols", ws(1, .97, .85, .6), CU),
  inout=("side", ["trans", d("motor", s=.9)]),
  ex1=("cols", [d("zen"), d("zen", hot=.4), d("zen", hot=1)], CU),
  ex2=("cols", ["mic", "trans"], CU),
  d1=("cols", R3(.5, .8, 1.1), CU))
VIS[88] = dict(
  name=("cols", [d("trans", t="CE"), d("trans", t="CB"), d("trans", t="CC")], CU),
  card=("head", [d("trans", t="CE"), d("trans", t="CB"), d("trans", t="CC")]),
  build=("side", ["trans", "res"]),
  three=("side", ["mic", "trans", "speaker"]),
  team=("cols", [d("mic"), d("mic", v=.2), "speaker"], CU),
  ex1=("cols", ["tower", "radio", "speaker"], CU),
  ex2=("cols", ["guitar", d("led7", t="5.0"), "coil"], CU))
VIS[89] = dict(
  hook=("cols", [d("trans", s=.8), d("trans", s=1), d("meter", v=8800, dg=0, u="")]),
  ten=("cols", sp(.09, .5, .9, 1), CU),
  chain=("side", ["mic", "trans", "speaker"]),
  fix=("cols", sp(.35, .92), CU),
  mro=("cols", [ME(1.2), ME(.8), ME(.5)], CU),
  pow=("cols", [d("lamp", v=.3), d("lamp", v=1), d("lamp", v=.3)], CU),
  ex1=("cols", [ME(1.7), d("scope", tr=[["dc", "dec", .5, 0]]), d("scope", tr=[["dc", "bin", .9, 0]])], CU),
  ex2=("cols", [d("headphones", s=1), d("headphones", s=.8), d("headphones", s=.6)], CU))
VIS[90] = dict(
  plan=("side", ["cap", "trans", "res"]),
  p2=("side", ["mic", "trans", "res"]),
  p3=("cols", [d("cap", s=1.1), d("res", s=.7), d("res", s=1)], CU),
  p4=("side", [d("trans"), "res"]),
  p5=("side", [d("scope", tr=[["sin", "dec", .9, 0]]), "trans"]),
  ex1=("cols", ["heart", "mic", "trans", "headphones"]),
  doc=("cols", [d("speaker", v=0), d("cap", v=.02, open=1), d("ccap"), d("trans", hot=1)], CU),
  d1=("cols", [d("trans", s=.75), d("trans", s=.95), d("trans", s=1.1)], CU))
VIS[91] = dict(
  why=("cols", [d("res", s=.3), d("res", s=.65), d("res", s=1.1)], CU),
  cor=("cols", [d("cap", s=.65), d("cap", s=.65), d("cap", s=1.1)], CU),
  fix=("cols", [d("cap", s=.7), d("cap", s=.9), d("cap", s=1.15)], CU),
  size=("cols", [d("cap", s=.7), d("cap", s=.9), d("cap", s=1.15)], CU),
  ex1=("cols", ["ear", d("speaker", v=.1), "headphones"]),
  ex2=("cols", ["fan", "train", "speaker"], CU),
  d1=("cols", [d("clock", v=3), d("clock", v=1), d("clock", v=.2)], CU))
VIS[92] = dict(
  rule=("cols", C3(.35, .6, .85, 1.1), CU),
  three=("cols", C3(1.15, .8, .4, .4), CU),
  ex1=("head", ["heart", "heart"]),
  ex2=("side", ["chip", "ccap"]),
  ex3=("side", ["radio", "ccap"]),
  d1=("cols", C3(.5, .8, 1.1), CU))
VIS[93] = dict(
  calc=("side", ["ccap", "res"]),
  out=("cols", [d("ccap", s=1.1), d("ccap", s=.5)], CU),
  four=("cols", [d("battery"), d("speaker", v=.4), d("trans", s=.6), d("trans")], CU),
  ex1=("side", ["ear", "mic", "headphones"]),
  ex2=("cols", ["laptop", d("laser", s=.7, x=-.6), "tv"], CU))
VIS[93]["ex2"] = ("cols", ["laptop", "chip", "tv"], CU)
VIS[94] = dict(
  beta=("cols", [d("trans"), d("trans", s=.85), d("trans", s=1.15)], CU),
  heat=("cols", [d("tran"), d("tran", hot=.4), d("tran", hot=1)], CU),
  ex1=("cols", ["chip", "tran", "coil"]),
  ex2=("cols", [d("tv", s=.9), "chip", "led", "trans"]),
  cmp=("head", ["trans", "tran", "chip"]),
  d1=("cols", [d("trans", s=.7), d("trans", s=.9), d("trans", s=1.1, hot=.6)], CU))
VIS[94]["in"] = ("cols", ["speaker", "trans", d("trans", s=1.2)], CU)
VIS[95] = dict(
  calc=("head", ["trans", d("trans", s=1.1)]),
  table=("cols", ws(1, .6, .3), CU),
  ex1=("cols", ["sat", "phone", "chip", "trans"]),
  ex2=("cols", ["charger", "tran", "chip"]),
  d1=("head", ["motor", "radio"]))
VIS[96] = dict(
  one=("cols", [ME(.58, dg=2), ME(.64, dg=2), ME(.70, dg=2)], CU),
  err=("cols", [d("trans", s=.65), d("trans", s=.8), d("trans", s=.95), d("trans", s=1.1)], CU),
  early=("cols", B3(.2, .6, 1, .05), CU),
  many=("cols", [d("trans", s=.75), d("trans", s=.95), d("trans", s=1.15), d("trans", s=.55)], CU),
  ex1=("cols", [d("car", light=1), d("led", v=.5), d("fuse", i=1)], CU),
  ex2=("cols", ["laptop", "battery", "chip", "lamp"]),
  d1=("cols", [T_(.3), T_(.5), T_(.7), T_(1)], CU))
VIS[97] = dict(
  weak=("side", ["trans", "battery", "res"]),
  tab=("cols", [d("trans", s=.75), d("trans", s=.95), d("trans", s=1.1)], CU),
  load=("cols", B3(.25, .6, 1), CU),
  calc=("cols", R3(1.1, .8, .5), CU),
  bonus=("cols", B3(1, .6) + [None], CU),
  ex1=("side", [d("chip", t="741"), "res"]),
  ex2=("side", ["scope", "chip", "speaker"]),
  d1=("head", ["trans", "trans", "trans", "res"]))
VIS[98] = dict(
  table=("cols", ws(.02, .3, .8, 1), CU),
  gain=("side", ["trans", d("speaker", v=1)]),
  cmrr=("head", [None, wv("sin", s=.7), wv("sin", a=.1, s=.7), None], dict(merge=["at the bottom", "difference", "common", "ratio"])),
  ways=("cols", ["mic", "chip", d("scope"), "trans"], CU),
  ex1=("side", ["mic", "lamp", "speaker"]),
  ex2=("side", ["scope", "socket", "chip"]),
  d1=("side", ["battery", "trans"]))
VIS[99] = dict(
  bjt=("head", [d("trans", t="BJT"), d("trans", t="FET")]),
  on=("cols", [d("trans", t="BJT"), d("trans", t="JFET")], CU),
  pch=("head", [d("trans", t="N"), d("trans", t="P")]),
  ex1=("side", ["headphones", "mic", "trans"]),
  ex2=("side", ["water", "mic", "headphones"]),
  d1=("cols", [d("diode"), d("diode", lit=.3), d("diode", lit=1)], CU))
VIS[100] = dict(
  eq=("cols", [d("tank", **{"in": a}, out=a, v=.2 + .6 * a) for a in (1, .6, .3, .1)], CU),
  fix=("cols", [d("trans", s=.75), d("trans", s=.95), d("trans", s=1.15, hot=.6)], CU),
  help=("cols", [d("trans", s=.75), d("trans", s=.95), d("trans", s=1.15), d("res")], CU),
  rs=("cols", R3(.5, .8, 1.1), CU),
  ex1=("side", ["guitar", wv("sin", s=.8), "plane"]),
  ex2=("side", ["diode", "battery", "led"]),
  d1=("cols", [d("warn"), "res", d("res", s=.5)], CU))
TS = lambda *a: [d("trans", s=x) for x in a]
S_ = lambda *a: ("side", list(a))
H_ = lambda *a: ("head", list(a))
C_ = lambda *a: ("cols", list(a), CU)
X_ = lambda *a: ("cols", list(a))
F_ = lambda s=1, **q: d("trans", t="FET", s=s, **q)
BJ = lambda s=1, **q: d("trans", t="BJT", s=s, **q)
def TK(a, **q): return d("tank", **{"in": a}, out=a, v=.2 + .6 * a, **q)
VIS[101] = dict(gm=C_(*ws(1, .6, .3)), calc=C_(*R3(.5, .8, 1.05)), load=C_(*sp(1, .5, .3), "mic"), cmp=H_(BJ(), F_()),
  ex1=S_("house", "lamp", F_()), ex2=S_("fridge", d("meter", v=.06), F_()))
VIS[102] = dict(low=S_("ccap", "cap"), miller=S_(F_(), "ccap"), ex=C_("radio", d("speaker", v=1), d("speaker", v=.3)), cure=C_(d("speaker", v=.1), F_(), F_(1.1), "plug"),
  ex1=S_("car", F_()), ex2=S_("drill", F_()), d1=H_(BJ(), F_()))
VIS[103] = dict(prob=H_(F_(), "chip"), eq=C_(TK(.2), TK(.5), TK(1)), size=C_("motor", "tv", "phone"),
  ex1=S_("clock", "chip", "battery"), ex2=S_("tv", "chip"), d1=S_("plug", F_()))
VIS[104] = dict(eq=C_(TK(.25), TK(.7), TK(1)), table=H_(d("trans", t="N"), d("trans", t="P")), ex1=S_("charger", "chip", "socket"), ex2=S_("tower", d("warn")),
  d1=C_("lamp", "chip", "diode", "battery"))
VIS[105] = dict(ask=S_("meter", F_()), ron=C_(*R3(1.05, .8, .5)), ex1=S_("tv", "speaker", F_()), ex2=S_("battery", ME(5, dg=1, u="A"), d("tran", hot=.8)),
  d1=C_(d("tran"), d("tran", hot=1), d("tran", hot=.4)))
VIS[106] = dict(vg=C_(d("tran", hot=1), d("tran", hot=.5), d("tran")), calc=C_(d("chip", s=.8), "trans", d("chip", n=8)), body=S_(d("tran"), "diode", "battery"),
  ind=C_("lamp", "motor"), ex1=S_("flame", d("tran")), ex2=S_("drill", "battery"), d1=C_(d("tran"), d("tran"), d("tran")))
VIS[107] = dict(hook=C_(d("trans", s=1.1, hot=.5), F_(), F_(.8)), find=S_(ME(3, dg=1), "res"), test=C_(TS(1.1)[0], *TS(.95, .8), None), ratio=H_(BJ(), F_()),
  err=S_(F_(), F_()), ex1=S_("phone", "led", F_()), ex2=S_("chip", wv("sin", s=.8), "speaker"), d1=C_(d("trans"), "chip", "res"))
VIS[107]["hook"] = X_(None, None, None) if 0 else S_(F_(.9), F_(.9), F_(.9))
VIS[108] = dict(three=C_(*ws(.3, .6, 1)), root=H_(F_(), BJ()), ro=C_(*R3(1.05, .7, .4)), steps=S_("battery", "cap", F_()), calc=C_(R3(.5)[0], *R3(.8), "trans"),
  small=C_(*ws(.1, .4, 1)), body=S_("chip", F_()), ex1=S_("water", "chip", "laptop"), ex2=S_("phone", "chip", "battery"), d1=C_(*sp(.3, .7, .9, 1)))
VIS[109] = dict(wish=S_("mic", F_(), d("speaker", v=1)), s12=C_(*B3(1, .6, .2)), s3=S_(F_(), "res"), s5=S_("res", "res", "meter"), s6=C_("ccap", d("cap", s=1.1), d("cap", s=.7)),
  ch=C_("speaker", d("speaker", v=1), d("cap", v=.02, open=1), "res"), ex1=S_("heart", F_(), "tv"), ex2=S_("car", "tower", "coil"), d1=C_(*R3(.35, .6, .8, 1)))
VIS[110] = dict(hook=C_(*sp(1, .4, .1)), sfg=C_(*ws(.5, .8, .95, 1)), load=C_(*sp(1, .7, .4)), rout=S_(F_(), d("speaker", v=1)), rin=C_(*sp(1, .6, .2)),
  cable=C_("radio", "tv", "laptop"), cmp=H_(d("trans", t="CS"), d("trans", t="CD"), d("trans", t="CG")), ex1=S_("scope", F_(), "chip"), ex2=S_("chip", F_(), "tv"), d1=H_("mic", "speaker"))
VIS[111] = dict(plan=S_("meter", F_()), p4=S_(ME(2, dg=1, u="mA"), F_()), p6=S_(F_(), "res"), p7=S_("speaker", F_()), p8=S_("battery", d("trans", t="P")), p9=S_("motor", d("tran", hot=.6)),
  d1=S_(F_()))
VIS[112] = dict(hook=S_(BJ(), F_()), r2=C_(*B3(.5, .2, 1)), r3=H_(BJ(), F_()), r4=H_(BJ(), F_()), r5=C_(T_(.3), T_(.6), T_(1)), chip=S_("chip", d("flame")),
  ex1=S_("sun", "led", BJ()), ex2=S_("phone", "battery", F_()), d1=C_("lamp", "battery", "mic", "ear", "motor"))
VIS[113] = dict(hook=C_(d("tran", hot=1), d("tran", hot=.3)), prob=C_(*R3(.4, .65, 1.05)), idea=S_(d("junc"), d("tran")), loss=C_(*sp(.2, .5, 1)), freq=C_(d("tran"), d("tran", hot=.5), d("tran", hot=1)),
  map=C_("drill", "train", "car", "tower"), ex1=S_("train", "motor", "speaker"), ex2=S_("camera", "lamp", "cap"), d1=C_("car", "battery", "train"))
VIS[114] = dict(lay=X_("diode", "trans", d("tran")), ex1=S_("tower", "factory", "led"), ex2=S_("zen", d("fuse", i=1), "chip"), d1=H_(d("tran"), d("tran")))
VIS[115] = dict(old=C_(d("res", hot=1), d("tran")), diac=C_(*[d("diode", lit=x) for x in (0, .1, 1, 1)]), ex1=S_("fan", "chip"), ex2=S_("flame", "chip"))
VIS[115]["d1"] = H_("lamp", "led")
TR = lambda *a: [d("tran", hot=x) for x in a]
VIS[116] = dict(one=C_(*ws(.1, .4, 1)), why=S_("trans", "res"), idea=S_(wv("sin", a=.2, s=.8), "trans", "trans"), rule=S_("speaker", "trans", "trans"), loads=C_(*sp(1, .5, .1)),
  fol=C_(d("speaker", v=.3), d("trans"), d("speaker", v=1)), db=S_("trans", "trans"), jobs=H_("mic", "trans", "speaker"), ex2=S_("phone", "water", "tower"))
VIS[117] = dict(drift=C_(T_(.3), T_(.6), T_(1)), cost=H_("ccap", "warn"), ex2=C_("ccap", "chip", "warn"))
VIS[118] = dict(mis=S_("trans", "speaker"), three=C_(*sp(.2, 1, .4)), hand=C_(d("speaker", s=.9), d("speaker", s=1.1), "headphones"), inter=C_("res", "trafo"),
  iron=C_(d("trafo", s=.45), d("trafo", s=.7), d("trafo", s=1)), cmp=H_("res", "trafo"), d1=S_("trafo", "speaker"))
VIS[119] = dict(first=C_(*TS(1.1, .95, .8)), pair=C_(d("trans"), "chip", d("chip", s=1.2)), ways=S_("trans", "zen", "trans"), ex1=S_("flame", "chip"), cmp=H_("ccap", "trafo", "plug"))
VIS[120] = dict(heat=C_(*TR(0, .4, 1)), ex1=C_("mic", d("speaker", s=.7), d("speaker", s=1.1, v=1)), ex2=S_("tv", "chip", "flame"))
VIS[121] = dict(design=C_(*B3(.5, .3, 1)), limits=H_("speaker", "trafo"), ex1=S_("guitar", "trafo", "speaker"), ex2=S_("phone", "coil", "tower"), d1=C_("battery", "trafo"))
VIS[122] = dict(idea=C_(d("tran", hot=1), d("tran")), eff=S_("battery", d("speaker", v=1)), hot=C_(*TR(.1, .5, 1)), three=C_(*sp(.3, .6, 1)), ex2=C_(d("battery", v=.1), d("battery", v=1)),
  d1=H_(d("trans", t="NPN"), d("trans", t="PNP")))
VIS[123] = dict(quiet=C_(*ws(1, .4, .08)), much=C_(*TR(0, .3, 1)), run=C_(T_(.3), T_(.6), T_(1)), d1=H_(d("speaker"), d("speaker", v=1)))
VIS[124] = dict(num=S_("scope", "meter"), music=C_(*ws(1, .4, .03)), ok=C_("speaker", "tv", "radio"), cmp=C_("mic", "motor", "speaker", "tower"), ex2=C_("clock", "chip", "chip", "car"))
VIS[125] = dict(heat=H_(d("tran", hot=1), "chip"), ex1=S_("tv", "chip", "speaker"), d1=S_("chip", wv("chop", s=.8)))
VIS[126] = dict(law=H_("battery", "flame"), find=S_(d("tran", hot=1), d("thermo", v=.9)), p2=C_(*TR(.3, 1, .6)), ex2=S_("sat", "sun"), d1=C_(d("tran", hot=1), d("tran", hot=.4), d("tran")))
VIS[127] = dict(z=S_("coil", "ccap", "radio"), cmp=H_("coil", "coil", "coil"))
VIS[128] = dict(three=X_(*sp(.1, .4, 1)), cure=S_("res", "speaker", T_(0)), nf=S_("mic", "trans", "speaker"), d1=S_("res", "phone"))
VIS[129] = dict(form=S_("trans", "res"), beta=C_(*ws(.4, .8, .1)), price=H_(d("speaker", v=.3), d("speaker", v=1)), ex1=S_("phone", "water", "tower"))
VIS[130] = dict(map=S_("meter", "chip"), old=C_("trans", "res", "trans", "trans"), ex2=S_(ME(10, dg=0, u="mA"), "battery"))
OP = d("chip", t="op-amp")
IQ = S_(OP, "scope")
VIS[131] = dict(num=S_("trans", "res"), rule=S_("meter", "chip"), ex2=S_("speaker", "chip"), d1=H_(d("speaker", v=.3), d("speaker", v=1)))
VIS[132] = dict(steps=S_("chip", "res"), p3=S_("meter", "chip"), trap=H_("warn", "chip"), d1=C_(*ws(.1, .4, .8, 1)))
VIS[133] = dict(cap=S_("ccap", "chip"), rules=H_("res", "chip"), ex1=S_("camera", "chip", "sun"), ex2=S_("chip", "diode", "meter"))
VIS[134] = dict(real=S_(d("chip", t="741")), ex1=S_("guitar", OP, "speaker"), ex2=S_("ear", d("thermo", v=.7), OP))
VIS[135] = dict(dirt=S_("plug", OP, T_(.6)), ideal=S_(d("chip", t="741")), when=S_(d("chip", t="741"), "lamp"), ex2=S_("usb", "plug", "chip"))
VIS[136] = dict(rules=S_(OP, "meter"), more=C_(*ws(1, .5, .3)), ex1=S_(ME(0, dg=3), OP), d1=H_("plug", OP))
VIS[137] = dict(three=C_(*ws(.5, 1, .05)), pick=C_(d("res", s=.5, hot=1), d("res", s=1.05), d("res", s=.8)), ex2=S_("socket", "res", "chip"), d1=S_("speaker", "thermo", OP))
VIS[138] = dict(three=C_(*ws(.5, 1, .2)), rin=C_("trans", OP, OP), cmp=H_(OP, OP), ex2=S_("water", "mic", "headphones"))
VIS[139] = dict(three=S_("mic", "mic", OP))
VIS[140] = dict(hook=S_(ME(2.501, dg=3), OP), nums=S_("meter", OP), gain=C_(*R3(1, .75, .5), None), int=IQ)
VIS[141] = dict(nums=S_("clock", "ccap", OP), trin=S_("scope", "ccap"), int=IQ)
VIS[142] = dict(calc=S_("scope", "ccap"), nums=S_("ccap", OP), d1=S_("ccap", "speaker"), int=IQ)
VIS[143] = dict(hook=S_("battery", OP), loads=C_(*R3(.35, .6, .8, 1)), nums=S_("res", OP), ivn=S_("sun", "res", OP), int=IQ)
VIS[144] = dict(what=C_(*sp(.2, .4, .6, 1)), nums=S_("diode", "meter"), mul=("side", ["diode", OP], dict(lines=1)), ex2=C_(*sp(1, .6, .3, .1)), int=IQ)
VIS[145] = dict(nums=S_("meter", "lamp"), chip=H_(OP, "chip"), int=IQ)
VIS[146] = dict(lim=S_(OP, "res"), nums=S_("res", "scope"), int=IQ)
VIS[147] = dict(small=S_("diode", OP), two=("side", ["diode", "diode", OP], dict(lines=1)), nums=S_(wv("sin", s=.8), wv("full", s=.8)), int=IQ)
VIS[148] = dict(droop=C_("res", "meter", OP), why=S_("scope", "clock"), size=C_(*C3(.5, .8, 1.1)), int=IQ)
VIS[149] = dict(prob=C_(*sp(1, .85, .5, .15)), nums=C_("mic", "speaker", "thermo"), comp=C_(*ws(1, .6, .3, .12)), ex2=S_("heart", "headphones"), d1=C_(*sp(.33, .5, .8)), int=IQ)
VIS[150] = dict(calc=S_("ccap", "res"), n2=C_(*sp(.4, .1, 0, .4)), ap2=C_(*ws(1, 1, 1)), ex1=("add", [d("phone", x=3.2, y=-.4, s=.55), d("chip", x=6.0, y=-.4, s=.55)]), int=IQ)

def IV(*a): return S_(*a)
Z = "scope"
VIS[151] = dict(nums=C_(*ws(1, .6, .3, .12)), choose=C_("chip", "ccap", "scope"), count=S_("speaker", "chip"), int=IV(OP))
VIS[152] = dict(fp=S_("scope", OP), gbw=C_(*ws(.1, .5, 1)), bias=C_(*R3(.4, .7, 1.05), None), cm=C_(*ws(1, .4, .08)), d1=C_("speaker", "thermo", "res", "ear"), int=IV(OP))
VIS[153] = dict(rules=S_(OP, "meter"), why=S_("res", OP), d1=S_(OP))
VIS[154] = dict(p7=S_(OP, "scope"), d1=C_("ccap", "ccap", "res", "chip"), int=IV(OP))
VIS[155] = dict(start=C_(*ws(.2, .5, 1)), bark=S_(OP, wv("sin", s=.8)), int=IV(OP))
VIS[156] = dict(f=S_("coil", "ccap"), q=C_("res", "coil", "clock"), int=IV("coil", "ccap"))
VIS[157] = dict(f=S_("coil", "ccap"), mut=S_("coil"), ex2=S_("radio", "tower"), int=IV("coil", "radio"))
VIS[158] = dict(f=S_("coil", "ccap", "ccap"), cmp=H_("coil", "ccap"), int=IV("coil", "ccap"))
VIS[159] = dict(f=S_("coil", "ccap"), price=S_("ccap", "warn"), int=IV("coil", "ccap"))
VIS[160] = dict(f=S_("res", "ccap"), bjt=H_(OP, "trans"), int=IV("res", "ccap"))
VIS[161] = dict(f=S_("res", "ccap"), int=IV("res", OP))
VIS[162] = dict(load=S_("clock", "ccap"), int=IV("clock", "chip"))
VIS[163] = dict(ex2=S_("phone", "trans", "trans"), int=IV("coil", "res"))
VIS[165] = dict(int=IV("trans", "diode"))
VIS[166] = dict(f=S_("led", "cap"), lim=S_("trans", "battery"), int=IV("trans", "cap"))
VIS[167] = dict(f=S_("lamp", "cap"), int=IV("clock", "ccap"))
VIS[168] = dict(int=IV("lamp", "trans"))
VIS[169] = dict(err=S_("scope", "ccap"), int=IV("scope", "ccap"))
VIS[170] = dict(eq=S_(OP, "ccap"), int=IV(OP, "ccap"))
VIS[171] = dict(f=S_("res", "ccap"), int=IV("trans", "ccap"))
VIS[172] = dict(int=IV("battery", "coil"))
VIS[173] = dict(sine=S_("coil", "scope"), int=IV("clock", "chip"))
VIS[174] = dict(int=IV("diode", "scope"))
T5 = d("chip", t="555")
for _n, _b in ((175, "ccap"), (176, "ccap"), (177, "res")): VIS[_n] = dict(int=IV(T5, _b))
VIS[178] = dict(n1=S_(T5, "res", "ccap"), d1=S_(T5, "diode"))
VIS[179] = dict(int=IV(OP, "scope"))
VIS[180] = dict(int=IV("clock", "chip"))
VIS[181] = dict(int=IV("radio", "tower"))
VIS[182] = dict(int=IV("meter", "trans"))
VIS[15] = dict(henry=S_("coil", "scope"))
VIS[16] = dict(three=S_("coil", "res"), spark=C_(*R3(.5, .75, 1)), mirror=H_("ccap", "coil"), d1=S_("coil", "res"))
VIS[17] = dict(num=S_("coil", "coil"))
VIS[18] = dict(num=S_("trafo"), far=S_("tower", "trafo"), d2=H_("res", "trafo"))
VIS[19] = dict(eff=S_("trafo", d("thermo", v=.6)))
VIS[20] = dict(num=S_("coil", "ccap"), dc=S_("battery", "coil", "ccap"), z3=S_("res", "coil", "ccap"))
VIS[21] = dict(ten=S_("scope"))
VIS[22] = dict(count=S_("chip"), ex3=X_("charger", "usb", "car"))
VIS[23] = dict(num=S_("junc"), d2=S_("junc", "chip"))
VIS[24] = dict(num=S_("junc", "meter"), rho=S_("res"), hnum=S_("chip", "meter"))
VIS[25] = dict(num=S_("junc", "diode"))
VIS[26] = dict(three=S_("battery", "diode", "res"))
VIS[27] = dict(both=H_("zen", d("zen", hot=.6)), dead=S_(d("zen"), d("zen", hot=1)))
VIS[28] = dict(three=S_("diode", d("thermo", v=.7)), ex1=S_(ME(.62, dg=2), "diode"))
VIS[29] = dict(cmp=S_("socket", "diode"), m3=S_("diode", d("diode", hot=1)), ex3=S_("led", "battery"))
VIS[30] = dict(hook=S_("diode"), rule=S_("diode", "meter"), d1=S_("diode", "scope"))
