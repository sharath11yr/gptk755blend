from tallkit import Shorts
S = Shorts(__file__, "de10_logic_levels_and_pulses"); T = ("pulse", "digital electronics")
S.add("servo", "One wire moves a robot arm", "1.75 ms = ? degrees", "1.75 ms = 135°", "2.3", "How One Pulse Moves a Servo Motor #shorts", "1 ms is zero degrees, 2 ms is 180 degrees. Only the width counts.",
 [dict(k="set", y=1.05, x=0.05, s=0.48, at="0.1", set=dict(type="servo", num="0.1", steps=[[1.75, "0.1"]], deg="2.3", marks="1.1", **{"from": 1})),
  dict(k="txt", y=-0.85, h=0.66, v=[["1 ms  =  0°", "1.1", "bin"], ["1.75 − 1 = 0.75", "1.2", "dec"], ["2 ms  =  180°", "1.3", "bin"], ["1 ms more = 180° more", "2.1", "soft"], ["0.75 × 180°", "2.2"], ["= 135°", "2.3", "dec"]], off="3.1"), dict(k="rows", y=-0.95, gap=0.9, h=0.68, items=[dict(t="1.5 ms  →  90°", at="3.1", c="oct"), dict(t="1.25 ms  →  45°", at="3.2", c="oct")])],
 "A servo motor gets |a pulse of one point seven five milliseconds. How far does the arm turn?",
 "The first millisecond |is only the start: zero degrees. |What's left is zero point seven five. |And with two milliseconds, the arm is at one hundred eighty degrees.",
 "|So one millisecond more means one hundred eighty degrees more. |We have three quarters of it. |One hundred thirty five degrees!",
 "Now you try. |One and a half milliseconds: the middle, ninety degrees. |One and a quarter: forty five. The level is always the same. Only the time talks.", tags=("servo motor", "pwm", *T), acc="dec")
S.add("sonar", "The eyes of a robot car", "echo after 2.9 ms = ? cm", "2.9 ms = 50 cm", "2.2", "How Far Is the Wall? Ask the Echo #shorts", "Time times the speed of sound, divided by two.",
 [dict(k="set", y=1.05, s=0.5, at="0", set=dict(type="sonar", show="0", wire="0", far="0.1", high="1.3", back="1.4", half="2.1")),
  dict(k="txt", y=-1.35, h=0.7, v=[["the echo needs 2.9 ms", "0.2", "bin"], ["sound: 34.3 cm in 1 ms", "1.1", "soft"], ["2.9 × 34.3 = 99.5 cm", "1.2"], ["to the wall …", "1.3", "oct"], ["… and back!", "1.4", "dec"], ["99.5 ÷ 2 = 50 cm", "2.1", "bin"], ["short way: ms × 17", "3.1", "dec"]])],
 "A small sensor sends a sound to |a wall, and the echo comes back. |After two point nine milliseconds. How far is the wall?",
 "|Sound flies about thirty four centimeters in one millisecond. |So in this time, it flew about one hundred. But be careful! |It flew to the wall, |and it flew back.",
 "|So take one half of it. |The wall is fifty centimeters away.",
 "Here's a faster way: |milliseconds, times seventeen. Because half of thirty four is seventeen. Most beginners forget the way back, and their robot stops much too early, or too late.", tags=("ultrasonic sensor", "hc-sr04", *T), acc="bin")
S.add("duty", "How to dim a lamp", "on 5 ms, off 15 ms = ?", "25 % on = 1.25 V", "2.2", "Dim a Lamp With Only On and Off #shorts", "The time on, divided by the whole time.",
 [dict(k="strip", y=2.2, u=0.36, h=1.0, parts=[[5, "0.1", "bin", "5"], [15, "0.2", "#33414f", "15 ms"]]), dict(k="rows", y=0.8, gap=0.95, h=0.7, items=[dict(t="one round: 5 + 15 = 20 ms", at="1.1"), dict(t="5 ÷ 20 = 25 %", at="1.2", c="dec")]),
  dict(k="txt", y=-1.1, h=0.7, v=[["25 % of 5 V", "2.1", "soft"], ["= 1.25 V", "2.2", "bin"], ["10 ms on:  50 %", "3.1", "dec"], ["20 ms on:  100 %", "3.2", "dec"]]), dict(k="lamp", y=-2.35, r=0.6, c="#ffb020", v=0.25, at="0.1", on="1.2", off="3.1"), dict(k="lamp", y=-2.35, r=0.6, c="#ffb020", v=0.5, at="3.1", on="3.1", off="3.2"), dict(k="lamp", y=-2.35, r=0.6, c="#ffb020", v=1, at="3.2", on="3.2")],
 "A pin can only be on or off. |Five milliseconds on, |fifteen milliseconds off, again and again. How bright is the lamp?",
 "|One full round takes twenty milliseconds. |It's on for five of them. Five divided by twenty: one quarter. Twenty five percent.",
 "So the lamp |gets a quarter of the five volts. |In the middle, that's one point two five volts.",
 "|On for ten: half. |On all the time: full light. Your eye is too slow to see it blink. This trick is called pulse width modulation, and it's in every phone screen.", tags=("pwm", "duty cycle", *T), acc="dec")
S.add("forbid", "A question without an answer", "1.4 V = 1 or 0?", "1.4 V = nobody knows", "2.1", "1.4 Volts: Is It a 1 or a 0? #shorts", "Between the two ranges, no chip promises anything.",
 [dict(k="levels", n=3, v=1, w=5.0, h=4.6, y=0.3, x=0.3, at="0.1", names=["0", "?", "1"], noise="2.2", amp=0.3), dict(k="txt", y=3.2, h=0.6, v=[["0 to 0.8 V  =  0", "1.1", "oct"], ["2 to 5 V  =  1", "1.2", "bin"], ["1.4 V: in between", "1.3", "red"], ["today a 1, tomorrow a 0", "2.2", "red"], ["so give every wire a clear level", "3.1", "bin"]])],
 "On the input of a chip, you measure |one point four volts. Is this a one, or a zero?",
 "In many chips with five volts: |up to zero point eight volts, it's a zero. |From two volts on, it's a one. |And one point four?",
 "|Nobody promises you anything! |One chip reads a one, the next one reads a zero. And when it gets warm, it may change its mind.",
 "That's why a wire must never hang in the air. |Connect it to plus or to ground over a resistor, and the chip always knows what you mean. Most strange errors on a breadboard come from exactly this.", tags=("logic levels", "ttl", *T), acc="red")
S.add("rise", "How fast is a pulse?", "10 % at 3 ns, 90 % at 11 ns", "rise time = 8 ns", "1.3", "Rise Time in 30 Seconds #shorts", "From ten percent to ninety percent.",
 [dict(k="set", y=1.1, x=0.2, s=0.5, at="0.1", set=dict(type="riseex", p10="1.1", p90="1.2", c1="1.1", c2="1.2", res="1.3")),
  dict(k="txt", y=-1.5, h=0.62, v=[["10 % of 5 V = 0.5 V", "1.1"], ["90 % of 5 V = 4.5 V", "1.2"], ["11 − 3 = 8 ns", "1.3", "bin"], ["where does it begin? hard to see", "2.1", "soft"], ["round corners", "2.2", "red"], ["10 % and 90 %: easy to find", "2.3", "bin"], ["light: only 2.4 m in 8 ns", "3.1", "dec"]])],
 "A pulse goes |from zero to five volts, but not at once. How do you measure how fast it is?",
 "You need two points. |Ten percent: half a volt, after three nanoseconds. |Ninety percent: four and a half volts, after eleven. |Eleven minus three: the rise time is eight nanoseconds.",
 "Why not from zero to one hundred? |Because nobody can see where it really begins, |the corners are round. |Ten and ninety percent are easy to find.",
 "And how short is that? |In eight nanoseconds, even light only flies about two and a half meters!", tags=("rise time", *T), acc="bin")
S.save()
