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
  hook=("side", [d("man", s=.8), "speaker", "guitar"]),
  idea=("cols", [d("speaker", v=.2, s=.5), d("speaker", v=.5, s=.75), d("speaker", v=1)], dict(lab=1)),
  pairs=("cols", [d("speaker", v=1), d("speaker", v=.6, s=.8), d("speaker", v=.3, s=.6)], dict(lab=1)),
  mix=("cols", [d("speaker", v=.5, s=.7), d("speaker", v=.3, s=.5), d("speaker", v=1), d("speaker", v=.1, s=.35)], dict(lab=1)),
  form=("side", ["mic", "speaker"]),
  three=("cols", [wv("sin"), wv("sin", a=.71), wv("sin", a=.12), wv("sin", a=.03)], dict(lab=1)),
  ex2=("cols", [d("speaker", v=1, s=1.1), d("speaker", v=.5, s=.9), d("speaker", v=.1, s=.7)], dict(lab=1)),
  d1=("side", ["speaker", d("ear", at="0")]))
