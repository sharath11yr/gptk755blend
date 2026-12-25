from tallkit import Shorts
S = Shorts(__file__, "de11_components_and_operations"); T = ("digital system", "digital electronics")
S.add("card", "The computer in your pocket", "A bank card: where's the battery?", "the machine gives the power", "2.2", "Your Bank Card Is a Computer Without a Battery #shorts", "Processor, memory and a secret key, under a small gold square.",
 [dict(k="set", y=1.0, x=-0.25, s=0.44, at="0.1", set=dict(type="card", gold="0.2", cpu="1.1", ram="1.2", rom="1.3", key="1.4", nobat="2.1", pins="2.2", vcc="2.3", io="2.4")),
  dict(k="txt", y=-1.2, h=0.64, v=[["CPU: it calculates", "1.1", "hex"], ["RAM: the numbers of now", "1.2", "bin"], ["ROM: the program", "1.3", "dec"], ["the key never leaves the card", "1.4", "red"], ["no battery!", "2.1", "red"], ["one gold field: the power", "2.3", "red"], ["another one: the bits", "2.4", "bin"], ["a coil in the card makes the power", "3.1", "oct"]])],
 "This card |is a complete computer. Look at |the small gold square. What's under it?",
 "|A processor, that can calculate. |A small memory for the numbers of now. |A memory for the program. |And one more, with a secret key that never leaves the card.",
 "But a computer needs electricity. Where's the battery? |There's none! |When you put the card into the machine, |one gold field brings the power, |and another one carries the bits.",
 "And when you only hold it near? |Then a thin coil in the card makes electricity from the magnetic field of the machine. It wakes up, calculates one answer, and falls asleep again.", tags=("smart card", "bank card chip", *T), acc="dec")
S.add("bar", "The last number of a barcode", "12 digits: the 13th = ?", "the last digit is 8", "2.2", "Why the Last Barcode Digit Is Never Random #shorts", "Times one, times three, and up to the next ten.",
 [dict(k="tiles", t="890123456712", y=2.4, at="0.1", w=0.56, under=[["1" if i % 2 == 0 else "3", "1.1", "oct" if i % 2 == 0 else "dec"] for i in range(12)]),
  dict(k="rows", y=0.75, gap=0.95, h=0.7, items=[dict(t="× 1:  8+0+2+4+6+1 = 21", at="1.2", c="oct"), dict(t="× 3:  9+1+3+5+7+2 = 27", at="1.3", c="dec"), dict(t="21 + 3 × 27 = 102", at="1.4")]), dict(k="txt", y=-2.15, h=0.72, v=[["up to the next ten: 110", "2.1", "soft"], ["110 − 102 = 8", "2.2", "bin"], ["wrong digit?  no beep!", "3.1", "red"]])],
 "On a packet in the shop, you see twelve numbers, |and then one more. This last one isn't random. Can you find it?",
 "Write |one, three, one, three under the digits. |The digits with a one: together twenty one. |The digits with a three: twenty seven, and that times three. |Together one hundred and two.",
 "Now go up |to the next full ten: one hundred and ten. |Eight are missing. So the last digit is eight!",
 "The scanner calculates this every time. |If one digit was read wrong, the sum isn't a full ten, and there's no beep. Take a packet from your kitchen, and try it.", tags=("barcode", "check digit", "ean-13", *T), acc="bin")
S.add("ninety", "One number, two codes", "90 for a display = ?", "90 = 1001 0000", "2.2", "Why a Display Doesn't Understand Binary #shorts", "Every digit gets its own four bits.",
 [dict(k="num", y=2.5, size=1.7, v=[["90", "0.1", "dec"]]), dict(k="tiles", t="1011010", y=0.8, at="1.1", w=0.86, off="2.1"), dict(k="tiles", t="10010000", y=0.8, at="2.2", w=0.78, group=4, groupAt="2.2"), dict(k="txt", y=-0.5, h=0.66, v=[["64 + 16 + 8 + 2 = 90", "1.1", "soft"], ["which bits are the 9?", "1.2", "red"], ["9 = 1001,   0 = 0000", "2.2", "bin"], ["7 lamps for every digit", "3.1", "dec"]]),
  dict(k="tiles", t="90", y=-2.0, at="3.1", w=1.3, colors=["red", "red"])],
 "A shop computer wants to show |ninety on the display. In binary, that's easy. Or is it?",
 "|Sixty four, sixteen, eight and two. Seven bits, and the number is right. |But the display has two digits. Which of these bits are the nine? You can't see it!",
 "|So we change the code. Every digit gets its own four bits. |Nine is one zero zero one, and zero is four zeros.",
 "Now it's easy: |four bits go to each digit, and a small circuit switches on the right lamps. This code is called BCD, and it's in every calculator, every fuel pump and every lift.", tags=("bcd", "code conversion", *T), acc="dec")
S.add("calls", "30 calls on one wire", "30 calls = ? bits a second", "2,048,000 bits a second", "2.3", "How 30 Phone Calls Share One Wire #shorts", "A switch turns 8,000 times a second.",
 [dict(k="strip", y=2.3, u=0.225, h=0.95, parts=[[2, "0.1", "oct", "1"], [2, "0.1", "bin", "2"], [2, "0.1", "dec", "3"], [2, "0.1", "hex", "4"], [22, "0.2", "#33414f", "… 30 calls"], [2, "1.3", "red", "+2"]]),
  dict(k="rows", y=0.6, gap=0.92, h=0.66, items=[dict(t="one call: 8 bits each round", at="1.1"), dict(t="8,000 rounds a second", at="1.2"), dict(t="30 calls + 2 for order = 32", at="1.3", c="red")]), dict(k="txt", y=-2.15, h=0.72, v=[["32 × 8 = 256 bits a round", "2.1"], ["256 × 8,000", "2.2"], ["= 2,048,000", "2.3", "bin"], ["one bit: 0.49 µs", "3.1", "dec"]])],
 "|Thirty people talk at the same time, |over one single wire. And nobody hears the others. How?",
 "They take turns! |Each call may send eight bits, then the next one. |And this goes round eight thousand times in every second. |Two more places are for the order: where does a round begin?",
 "So thirty two times eight, |two hundred fifty six bits in a round. |Times eight thousand: |about two million bits in a second.",
 "|So one bit lasts only half a millionth of a second. This is called multiplexing. Telephone companies in India and Europe have used exactly this number for decades. Its name is E one.", tags=("multiplexing", "e1 line", *T), acc="bin")
S.save()
