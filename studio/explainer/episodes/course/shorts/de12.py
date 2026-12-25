from tallkit import Shorts
S = Shorts(__file__, "de12_advantages_and_limits"); T = ("digital vs analog", "digital electronics")
S.add("secret", "Can you read this?", "KHOOR = ?", "it says HELLO", "2.3", "Crack This Secret Message #shorts", "Every letter is a number. Take three away.",
 [dict(k="tiles", t="KHOOR", y=2.3, at="0.1", w=1.2, under=[["11", "1.1", "soft"], ["8", "1.1", "soft"], ["15", "1.1", "soft"], ["15", "1.1", "soft"], ["18", "1.1", "soft"]]), dict(k="txt", y=0.15, h=0.7, v=[["A = 1,  B = 2,  C = 3 …", "1.1", "soft"], ["the key: 3", "1.2", "red"], ["11 − 3 = 8 = H", "2.1"], ["8 − 3 = 5 = E", "2.2"], ["8, 5, 12, 12, 15", "2.3"], ["only 25 keys: easy to try", "3.1", "red"]]),
  dict(k="tiles", t="HELLO", y=-1.45, at="2.3", w=1.2, colors=["dec"] * 5), dict(k="tiles", t="H", x=-2.71, y=-1.45, at="2.1", w=1.2, colors=["dec"], off="2.3"), dict(k="tiles", t="E", x=-1.36, y=-1.45, at="2.2", w=1.2, colors=["dec"], off="2.3")],
 "Somebody sends you |this message. Can you read it?",
 "First, |every letter is a number. A is one, B is two. So K is eleven, H is eight. |And now you need the secret key. The key is three.",
 "Take three away. |Eleven minus three is eight: H. |Eight minus three is five: E. |And so on. Hello!",
 "In a computer, everything is a number, so everything can be locked with a calculation. |Of course, there are only twenty five keys here, you could try them all. Your bank uses a key so long, that all computers in the world would never finish.", tags=("encryption", "caesar cipher", *T), acc="dec")
S.add("wheel", "Why do wheels turn backwards?", "+40° looks like ?", "+40° looks like −5°", "2.2", "Why Wheels Turn Backwards in Films #shorts", "The camera is blind between two pictures.",
 [dict(k="set", y=1.05, s=0.49, at="0.1", set=dict(type="film", pics="0.2", slow="1.1", turn="1.2", mark="1.2", sees="2.1", again="2.2", often="3.2")),
  dict(k="txt", y=-1.25, h=0.66, v=[["8 spokes: one every 45°", "1.1", "soft"], ["until the next picture: +40°", "1.2", "dec"], ["45° − 40° = 5° behind", "2.1", "red"], ["the eye takes the short way", "2.2", "soft"], ["+45°: it stands still!", "3.1", "dec"], ["more than 2 pictures per step", "3.2", "bin"]])],
 "In a film, the car drives forward, but |its wheels turn backwards. |A film has only twenty four pictures in a second, and that's the reason.",
 "|This wheel has eight spokes, one every forty five degrees. |And from one picture to the next, it turns forty degrees.",
 "Now all spokes look the same. |So close to the old place, you see the next spoke. It's only five degrees behind. |Your eye takes the short way: it goes backwards!",
 "|With exactly forty five degrees, the wheel stands still. Every sensor has this problem. |So measure more than twice as fast as the thing can change.", tags=("aliasing", "wagon wheel effect", "sampling", *T), acc="red")
S.add("steps", "How small is one step?", "3.3 V with 12 bits = ?", "one step = 0.8 mV", "2.2", "How Exact Is the ADC of an ESP32? #shorts", "Two times more steps with every bit.",
 [dict(k="set", y=1.0, x=0, s=0.6, at="0.1", set=dict(type="finer", steps=["1.1", "1.2", "1.3", "1.4", "1.5"])),
  dict(k="txt", y=-1.35, h=0.75, v=[["12 bits: 4,096 steps", "1.6", "bin"], ["3.3 V ÷ 4,096", "2.1"], ["= 0.8 mV", "2.2", "bin"], ["read 2,048  →  1.65 V", "3.1", "dec"], ["read 4,095  →  the top", "3.2", "dec"]])],
 "The small ESP thirty two measures up to |three point three volts with twelve bits. How small is one step?",
 "With each bit, you get two times more steps. |One bit, two steps. |Two bits, four. |Three bits, eight. |Four bits, sixteen. |With eight bits, you hardly see them. |And with twelve bits, there are four thousand ninety six.",
 "|So cut three point three volts into four thousand ninety six pieces. |One piece is zero point eight millivolts.",
 "|If your program reads two thousand forty eight, it's the middle: one point six five volts. |The biggest number is four thousand ninety five, because we start at zero. And real chips shake a little, so take the middle of many readings.", tags=("esp32 adc", "resolution", *T), acc="bin")
S.add("copy", "A copy of a copy of a copy", "after 100 copies = ?", "digital: still perfect", "2.2", "Why a Digital Copy Never Gets Worse #shorts", "The copier asks: above the middle, or below?",
 [dict(k="levels", n=2, v=1, w=5.2, h=3.6, y=0.9, x=0.3, at="0.1", names=["0", "1"], noise="1.1", amp=0.5, off="2.2"), dict(k="levels", n=2, v=1, w=5.2, h=3.6, y=0.9, x=0.3, at="2.2", names=["0", "1"], noise="3.1", amp=1.0, hit=0, hitAt="3.1"), dict(k="txt", y=3.4, h=0.62, v=[["analog: the noise is copied too", "1.2", "red"], ["above the middle?  yes: 1", "2.1", "bin"], ["write a new, clean 1", "2.2", "bin"], ["too much noise: a wrong bit", "3.1", "red"]]), dict(k="rows", y=-1.6, gap=0.85, h=0.6, items=[dict(t="analog: 1 + 1 + 1 … more noise", at="1.2", c="red"), dict(t="digital: clean again every time", at="2.2", c="bin")])],
 "You copy a film. |Then you copy the copy, and again, one hundred times. How does it look?",
 "Every copy catches |a little noise. |On an old tape, the noise is copied too. So it grows, and after some copies, you only see snow.",
 "The digital copier asks one question: |is it above the middle, or below? Above, so it's a one. |And then it writes a new, clean one. The noise is gone!",
 "That's why the photo on your phone looks the same after one hundred copies. |Only when the noise is too big, a bit goes wrong. And later in our course, we'll repair even that.", tags=("noise margin", "digital copy", *T), acc="bin")
S.save()
