from tallkit import Shorts
S = Shorts(__file__, "de09_analog_and_digital"); T = ("analog and digital", "digital electronics")
S.add("step", "Put a voltage on the stairs", "5.7 V with 3 bits = ?", "5.7 V → 5 = 101", "2.1", "5.7 Volts in 3 Bits #shorts", "Three bits, eight steps. The voltage takes the step below.",
 [dict(k="levels", n=8, v=5, w=5.6, h=5.2, y=0.35, x=0.3, at="0.2", names=["0", "1", "2", "3", "4", "5", "6", "7"], real=0.7), dict(k="txt", y=3.35, h=0.6, v=[["3 bits = 8 steps", "1.1", "soft"], ["5.7 lies between 5 and 6", "1.2", "dec"], ["take the step below: 5", "2.1", "bin"], ["0.7 V is lost", "3.1", "red"]]), dict(k="tiles", t="101", y=-3.05, at="2.1", w=0.72)],
 "A sensor gives |five point seven volts. Your chip has only |three bits. Which number does it store?",
 "Three bits can count |eight things, so there are eight steps, from zero to seven. Each step is one volt. |Five point seven isn't one of them!",
 "So it takes the step just below. |Five. In binary: one zero one.",
 "And the zero point seven? |It's gone, forever. That's the price of digital. With one more bit, each step is only half as high, and the mistake gets half as big. Your phone uses sixteen bits for music.", tags=("quantization", "adc", *T), acc="bin")
S.add("voice", "One second of your voice", "1 second = ? bits", "1 second = 64,000 bits", "2.1", "How Many Bits Is One Second of Your Voice? #shorts", "8,000 measurements, 8 bits each.",
 [dict(k="set", y=1.35, s=0.5, at="0", set=dict(type="scope", rows=[dict(kind="voice", y=3.0, h=2.6, color="oct", at="0.1", label="your voice", smp=dict(n=32, at="1.1")), dict(kind="bits", bits="10110010", y=-0.75, h=2.4, color="bin", at="1.2", dig="1.2", label="one number: 8 bits")])),
  dict(k="num", y=-1.05, size=0.95, v=[["1 s", "0.1", "dec"], ["8,000", "1.1", "bin"], ["8,000 × 8", "1.2", "bin"], ["64,000 bits", "2.1", "bin"]]), dict(k="txt", y=-2.3, h=0.6, v=[["how many bits?", "0.1", "soft"], ["measured 8,000 times a second", "1.1", "soft"], ["every number has 8 bits", "1.2", "soft"], ["for one second", "2.1", "soft"], ["1 minute: 480,000 bytes", "3.1", "dec"], ["1 GB: about 35 hours", "3.2", "oct"]])],
 "You call a friend and |say hello. How many bits is one second of your voice?",
 "A small chip measures your voice |eight thousand times in every second. |And each measurement becomes a number with eight bits.",
 "So eight thousand times eight: |sixty four thousand bits. This number stands in every book about telephones.",
 "Go on. |One minute is four hundred eighty thousand bytes. |So one gigabyte holds nearly thirty five hours of talking. And your friend hears you, as if you were sitting next to each other.", tags=("pcm", "64 kbps", *T), acc="bin")
S.add("snow", "Old TV and new TV", "Why no snow today?", "digital: all or nothing", "2.2", "Why Old TVs Had Snow and New TVs Don't #shorts", "Analog becomes bad slowly. Digital is perfect, and then it breaks.",
 [dict(k="levels", n=2, v=1, w=5.6, h=3.4, y=1.0, x=0.3, at="1.2", names=["0", "1"], noise="2.1", amp=0.45), dict(k="txt", y=3.2, h=0.6, v=[["weak signal, a lot of noise", "0.1", "soft"], ["analog: every value counts", "1.1", "dec"], ["digital: only two ranges", "1.2", "bin"], ["still inside of “1”", "2.1", "bin"], ["perfect picture", "2.2", "bin"], ["too much noise: a wrong bit", "3.1", "red"]]),
  dict(k="rows", y=-1.5, gap=0.9, h=0.62, items=[dict(t="analog: bad, slowly", at="3.1", c="dec"), dict(t="digital: perfect … then gone", at="3.2", c="bin")])],
 "On an old television, |a weak signal made snow on the picture. On a new one, there's never any snow. Why?",
 "|In the old one, every little value of the voltage is a brightness. So each bit of noise is a wrong point. |The new one asks only: one, or zero?",
 "|The noise shakes the signal, but it's still in the range of the one. |So the bit is right, and the picture is perfect.",
 "But when the noise gets stronger, |bits fall over, and the picture |breaks into blocks, or it's gone. Analog gets bad slowly. Digital is perfect, until it isn't.", tags=("noise", "digital tv", *T), acc="bin")
S.add("watch", "A little trap", "Hands on a watch = analog?", "inside, it counts: digital", "2.2", "Is a Watch With Hands Analog? #shorts", "The hands look analog, but inside sits a counter.",
 [dict(k="set", y=1.15, s=0.95, at="0", off="3.1", set=dict(type="clocks", tick="0")),
  dict(k="txt", y=-1.5, h=0.68, v=[["analog?", "0.1", "dec"], ["tick … tick … tick", "0.2", "dec"], ["32,768 swings a second", "1.1", "bin"], ["15 times: ÷ 2", "1.2", "oct"], ["exactly one tick a second", "2.1", "dec"], ["steps, nothing in between", "2.2", "bin"], ["", "3.1"]]), dict(k="balls", y=-2.3, cols=15, r=0.2, v=[[15, "1.2", "oct"]], off="2.1"),
  dict(k="set", y=1.1, s=0.47, at="3.1", set=dict(type="volume", only="radio", knob="3.2")), dict(k="txt", y=-1.5, h=0.68, v=[["a sundial: analog", "3.1", "dec"], ["a radio knob: analog", "3.2", "dec"], ["something between two steps?", "3.3", "bin"]])],
 "A watch |with hands. Everybody says, that's analog. But look closely: |the second hand jumps. Tick, tick, tick.",
 "Inside is a small crystal. It swings |thirty two thousand, seven hundred sixty eight times a second. |Fifteen flip-flops divide it by two, again and again.",
 "What's left is |exactly one tick a second, and this tick moves the hand. |It's a counter! There's nothing between two steps. So inside, it's digital.",
 "Really analog is |the shadow of a sundial. |Or a knob on an old radio. |So don't ask how it looks. Ask: is there something between two steps?", tags=("quartz watch", *T), acc="dec")
S.save()
