from analib import *
L = A(__file__, "an43_lc_filters", "Coil, LC and Pi Filters", "Coil, LC and Pi Filters", "Analog Electronics · Lesson 43")
near = lambda a, b, t=.01: abs(a - b) <= t
pi = math.pi; w = 2 * pi * 100
XL = lambda l: w * l
XC = lambda c: 1 / (w * c)
div = lambda l, c: XC(c) / abs(XL(l) - XC(c))
assert near(XL(.1), 62.8, .1) and near(XC(1e-3), 1.592) and near(XC(470e-6), 3.386)
K = [(10e-3, 1e-3), (100e-3, 1e-3), (100e-3, 470e-6)]
Q = [1 / div(*k) for k in K]; print("LC", Q, [XL(k[0]) for k in K]); assert near(Q[0], 2.95) and near(Q[1], 38.5, .1) and near(Q[2], 17.6, .1)
RC = math.hypot(10, XC(1e-3)) / XC(1e-3); assert near(RC, 6.36, .02)
N = 4000
def sim(L_=None, C_=None, R=100, C1=None):
    """hills of 10 V at 100 per second (time in units of 10 ms) through L and C to the load, settled; C1 = tank before the coil"""
    dt = .08 / (8 * N); i = v = u = 0.; o = []
    for q in range(200 * N // 4):
        s = 10 * abs(math.sin(pi * (q * dt * 100)))
        if C1: u = max(s, u - i / C1 * dt); s = u
        if L_: i = max(0, i + (s - v) / L_ * dt)
        if C_: v += (i - v / R) / C_ * dt
        else: v = i * R
        o.append((v, i))
    o = o[-4 * N:]; return [(4 * q / len(o), o[q][0]) for q in range(0, len(o), len(o) // 200)]
raw = lambda c, at: dict(f=lambda t: 10 * abs(math.sin(pi * t)), c=c, at=at)
wl, wlc, wpi = sim(.3), sim(.1, 1e-3), sim(.1, 1e-3, C1=470e-6)
pp = lambda q: max(b for a, b in q) - min(b for a, b in q)
print("pp coil", pp(wl), "LC", pp(wlc), "pi", pp(wpi), "ends", wl[0], wlc[0], wpi[0], "mean", [sum(b for a, b in q) / len(q) for q in (wl, wlc, wpi)])
G = lambda *cs, **k: plot(-3.9, 1.6, 6.2, 4.0, (0, 4), (0, 11), list(cs), at="0", xt=[], yt=[(6.4, "6.4"), (10, "10")], **k)
def FI(kind, x0=-7.0):
    c = Ckt().BAT((x0, 3.8), (x0, -.8), "V", 10, nm="computer" if kind == "l" else "rectifier", lab=kind != "pi")
    if kind == "pi": c.wire((x0, 3.8), (-5.6, 3.8)).CP((-5.6, 3.8), (-5.6, -.8), "C1", 1e-3).L((-5.6, 3.8), (-3.0, 3.8), "L", .1)
    elif kind == "rc": c.R((x0, 3.8), (-3.0, 3.8), "R1", 10)
    elif kind == "swap": c.C((x0, 3.8), (-3.0, 3.8), "C", 1e-3)
    else: c.L((x0, 3.8), (-3.0, 3.8), "L", .1 if kind == "lc" else 1e-6)
    if kind == "swap": c.L((-3.0, 3.8), (-3.0, -.8), "L", .1, vt="")
    elif kind != "l": c.CP((-3.0, 3.8), (-3.0, -.8), "C" if kind != "pi" else "C2", 1e-3)
    c.wire((-3.0, 3.8), (-1.0, 3.8)).R((-1.0, 3.8), (-1.0, -.8), "RL", 100, lab=False).wire((-1.0, -.8), (-3.0, -.8)).wire((-3.0, -.8), (-5.6, -.8)).wire((-5.6, -.8), (x0, -.8))
    return c.dc([("0", {})])
L.board("hook", "", [FI("pi"), txt("tank,   flywheel,   tank", 4.0, 2.4, "0.1", "bin", .54), txt("ripple  ÷  almost 40", 4.0, 1.0, "0.2", "dec", .56)],
  "One capacitor still leaves a volt of ripple. You could take one that's forty times bigger. It'd be as big as a bucket! |Or you do it like this: a capacitor, a coil, and another capacitor. |The ripple becomes almost forty times smaller, with normal parts. How can a simple coil of wire do that?")
L.title("Today we add the coil. First alone, then together with a capacitor, and then the famous pi filter. And you calculate for yourself how much ripple is left.")
L.board("idea", "The coil is a flywheel", [G(raw("white", "0"), dict(p=wl, c="hex", at="0.2", sec=2.5)), txt("capacitor:   holds the VOLTAGE", 4.2, 3.4, "0.1", "bin", .42), txt("coil:   holds the CURRENT", 4.2, 2.3, "0.1", "hex", .44), txt("coil in the line  →  smoother", 4.2, .8, "0.2", "dec", .42)],
  ("Do you remember the coil from the passive parts? It hates it when its current changes. |The capacitor is a tank, it holds the voltage. The coil is a flywheel, it holds the current. So it has to sit in the line, where the current flows through it. |When the hill comes, the coil brakes the current, and stores energy in its magnetic field. In the valley, it gives it back, and pushes the current on. The violet line is what the load gets.", "Tank for voltage, flywheel for current"), acc="hex")
L.board("two", "Why the coil only sees the ripple", [*[txt(a, x, 3.7 - i * 1.3, f"0.{i}" if i else "0", cc if i else "white", .5) for i, r in enumerate([("", "steady part (DC)", "ripple (100 Hz)"), ("coil 100 mH", "0 Ω   passes", "63 Ω   blocks"), ("capacitor 1000 µF", "∞ Ω   blocks", "1.6 Ω   passes")]) for a, x, cc in zip(r, (-4.8, .2, 5.0), ("dec", "bin", "red")) if a], txt("2π · 100 · 0.1  =  63 Ω", 0, -.6, "0.3", "white", .5)],
  ("Remember, the output is a steady part, plus a ripple. Let's see what each part does with them. |For the steady part, the coil is only a piece of wire, almost zero ohm. But for the ripple, it's sixty three ohm. |The capacitor is the other way around. It lets no steady current through, but for the ripple, it's almost a short circuit: one point six ohm. |How did I get that? Two pi times one hundred hertz, times zero point one henry. One hundred hertz, because the bridge makes one hundred hills. So: coil in the line, capacitor across. Both work against the ripple.", "The coil blocks it, the capacitor swallows it"), acc="dec")
L.board("lc", "Together:  the LC filter", [FI("lc"), txt("ripple in:   shared by 63 Ω and 1.6 Ω", 4.2, 3.2, "0.1", "white", .36), txt("63 ÷ 1.6  →  about 40", 4.2, 2.1, "0.2", "dec", .5), txt("exactly:   38 times smaller", 4.2, 1.0, "0.3", "bin", .44)],
  ("Put them together. |The ripple meets two parts in a row, sixty three ohm and one point six ohm. It's a voltage divider! |Almost all of the ripple stays at the coil, and only a fortieth arrives at the output. |If you do it exactly, you subtract one, because coil and capacitor work in opposite directions: thirty eight times. And the steady part goes through, as if nothing was there.", "A voltage divider only for the ripple"), acc="bin")
L.board("calc", "Three filters by hand", [*[txt(a, x, 4.2 - i * 1.2, f"0.{i}" if i else "0", cc if i else "white", .46) for i, r in enumerate([("coil", "capacitor", "coil ÷ capacitor − 1", "ripple 3 V →"), ("10 mH", "1000 µF", "6.3 ÷ 1.6 − 1 = 3", "1.0 V"), ("100 mH", "1000 µF", "63 ÷ 1.6 − 1 = 38", "0.08 V"), ("100 mH", "470 µF", "63 ÷ 3.4 − 1 = 18", "0.17 V")]) for a, x, cc in zip(r, (-6.0, -3.0, 1.6, 6.0), ("hex", "dec", "white", "bin"))], txt("both twice as big   →   4 times smoother", 0, -.9, "0.4", "white", .48)],
  ("Now three filters. Behind a bridge with a peak of ten volts, a meter shows about three volts of ripple. You know that number from lesson forty one. |A small coil with ten millihenry: divided by three, one volt is left. |Ten times the coil: divided by thirty eight, only zero point zero eight volts. |With a smaller capacitor: divided by eighteen, zero point one seven. |If you double both, it gets four times better. That's why two medium parts are better than one giant one.", "Coil times capacitor counts"), acc="hex")
L.board("pi", "The pi filter", [FI("pi"), txt("C1:   the tank,  fills to the peak", 4.2, 3.4, "0.1", "dec", .4), txt("L + C2:   ÷ 38", 4.2, 2.3, "0.2", "bin", .5), txt("1 V   →   0.03 V", 4.2, 1.2, "0.3", "white", .5), txt("looks like the letter  π", 4.2, -.1, "0.4", "hex", .44)],
  ("The best known one has a second capacitor at the front. |C one works like in the last lesson: it stores the peak, and leaves perhaps one volt of ripple. |Then come the coil and C two, and they divide this volt again by thirty eight. |Less than three hundredths of a volt are left. |Two legs and a roof, it looks like the Greek letter pi. That's where the name comes from.", "Tank, flywheel, tank"), acc="bin")
L.board("cmp", "LC or pi?", [G(raw("white", "0"), dict(p=wlc, c="dec", at="0.1", sec=2), dict(p=wpi, c="bin", at="0.2", sec=2)), txt("LC:   at the average,  6.4 V", 4.2, 3.0, "0.1", "dec", .46), txt("pi:   near the peak,  more than 9 V", 4.2, 1.8, "0.2", "bin", .4), txt("LC keeps its voltage under load", 4.2, .3, "0.3", "white", .4)],
  ("Both make a flat line. So where's the difference? |The LC filter gives the average of the hills, about six point four volts, because the coil can't hold a peak. |The pi filter gives almost the peak, because of the first capacitor. |But the LC filter has two advantages. Its voltage hardly changes when the load takes more. And the current through the diodes flows all the time, without those brutal pulses. So: pi for more voltage and small currents, LC for large currents.", "LC: average.  Pi: peak."), acc="dec")
L.board("rc", "Cheap version:  a resistor instead of the coil", [FI("rc"), txt("10 Ω  and  1.6 Ω   →   ÷ 6", 4.2, 3.0, "0.1", "dec", .46), txt("but 0.1 A · 10 Ω  =  1 V lost", 4.2, 1.8, "0.2", "red", .42), txt("fine for a few milliampere", 4.2, .5, "0.3", "bin", .42)],
  ("A coil for one hundred hertz is big and heavy, full of iron. Can't we take a resistor? |Yes, we can. Ten ohm and one thousand microfarad divide the ripple by six. |But the resistor doesn't make a difference between ripple and steady current. At a tenth of an ampere, it also eats one volt of our output, and gets warm. |So it's only used for small currents, for example for the sensitive first stage of an amplifier.", "Cheap, but it also brakes the DC"), acc="oct")
L.board("ex1", "Real example 1:  small coils in every laptop", [*[txt(a, x, 3.7 - i * 1.3, f"0.{i}" if i else "0", cc if i else "white", .5) for i, r in enumerate([("ripple", "coil for 63 Ω", "size"), ("100 Hz", "100 mH", "a heavy iron block"), ("500 000 Hz", "0.02 mH", "a tiny cube")]) for a, x, cc in zip(r, (-5.0, 0, 5.0), ("dec", "hex", "bin"))], txt("5000 times faster   →   5000 times smaller", 0, -.5, "0.3", "white", .5)],
  ("If coils are so heavy, why is a laptop so light? |At one hundred hertz, you need a block of iron. |But a laptop doesn't have hills one hundred times per second. It chops the voltage five hundred thousand times per second! The faster, the more a coil blocks. So a tiny gray cube is enough. |Five thousand times faster, five thousand times less henry. On every computer board, next to the processor, you see a row of these cubes. Each of them is one LC filter.", "Faster ripple, smaller coil"), acc="hex")
assert near(2 * pi * 5e5 * 2e-5, 62.8, .1)
L.board("ex2", "Real example 2:  the thick bump on your monitor cable", [FI("l"), txt("cable  =  antenna", 4.2, 3.2, "0.1", "red", .5), txt("ferrite ring  =  coil with one turn", 4.2, 2.1, "0.2", "hex", .4), txt("picture passes,  radio noise doesn't", 4.2, .9, "0.3", "bin", .38)],
  ("On many cables, there's a strange thick bump near the end. What's inside? Nothing electronic, just a ring of ferrite. |A long cable is a perfect antenna. It'd send the noise of the computer into every radio in the room. |With the ring around it, the wire becomes a coil with one single turn. That's enough for very fast ripple of millions of hertz. |The power and the signal go through, the noise gets stuck, and becomes a little bit of heat.", "A coil with one single turn"), acc="red")
L.board("ex3", "Real example 3:  power lines across the sea", [txt("AC   →   rectifier   →   coil   →   500 km of cable", 0, 3.8, "0.1", "white", .46), plot(0, 1.4, 9.0, 2.6, (0, 4), (0, 11), [raw("white", "0.1"), dict(p=wl, c="hex", at="0.2", sec=2)], at="0.1", xt=[], yt=[]), txt("coil:   as big as a house", 0, -.9, "0.3", "dec", .52)],
  ("The largest filters in the world stand at the coast. |Between countries like Norway and Germany, electric power goes through the sea as DC, with hundreds of thousands of volts. |Giant rectifiers make it, and in many of these stations, a coil smooths the current. |It's as big as a small house, and it has a second job. If there's a short circuit in the cable, the current can't jump up. The flywheel gives the control system a few thousandths of a second to react. That saves the whole station.", "It smooths, and it buys time"), acc="dec")
L.doubt("why not put the coil across, and the capacitor in the line?", [FI("swap"), txt("C in the line:   output 0 V", 4.2, 3.2, "0.1", "dec", .44), txt("L across:   short circuit for DC", 4.2, 2.1, "0.2", "red", .42), txt("only the fast changes pass", 4.2, .8, "0.3", "bin", .46), txt("used in loudspeakers", 4.2, -.2, "0.3", "white", .46)],
  ("What if you swap them by mistake? |A capacitor in the line stops the steady current completely. The output would be zero. |And a coil across the output is a short circuit for the steady part. The fuse blows! |So swapped, it's a filter for the opposite: it only lets the fast changes through. And that's useful too, for example in a loudspeaker box, where the small speaker should only get the high tones.", "Swapped, it does the opposite"))
L.doubt("can an LC filter also make things worse?", [FI("lc"), txt("L and C can swing", 4.2, 3.2, "0.1", "red", .5), txt("100 mH, 1000 µF:   16 Hz", 4.2, 2.1, "0.2", "dec", .46), txt("16 Hz is far below 100 Hz:   good", 4.2, .9, "0.3", "bin", .4)],
  ("Yes, it can! A coil and a capacitor are also a swing. |This pair swings sixteen times per second. |The ripple comes one hundred times, that's far away, so everything's fine. |But if you choose small parts, and the swing gets near one hundred hertz, then every hill pushes the swing at the right moment. The ripple gets bigger instead of smaller. So always check: the own frequency has to be much lower than the ripple.", "Its own swing has to be much slower"))
assert near(1 / (2 * pi * math.sqrt(.1 * 1e-3)), 15.9, .1)
L.turn([["200 mH at 100 Hz:   how many ohm?", "dec"], ["with 1000 µF (1.6 Ω):   ÷ how much?", "hex"], ["10 A of load:   LC or pi?", "bin"]], "Your turn. |One: a coil has two hundred millihenry. How many ohm is it for one hundred hertz? |Two: behind it, there's a capacitor with one point six ohm for the ripple. How many times smaller does the ripple get? |Three: your load takes ten ampere. Do you choose the LC, or the pi filter?",
  [txt("2π · 100 · 0.2", 6.1, 3.7, "0", "dec", .4), txt("ratio − 1", 6.1, 1.95, "0", "hex", .46), txt("think of the pulses", 6.1, .2, "0", "bin", .36)])
L.end("Now you know every part of the first half of a power supply. Time for a workout! In the next lesson, we calculate complete circuits, just like in an exam: transformer, rectifier and capacitor.", "Next: rectifier and filter problems")
L.done()
