from tallkit import *
S = Shorts(__file__, "de121_synchronous_counter"); T = ("synchronous counter", "ripple counter", "counter",)
S.add("park", "The car brakes for nothing", "63 → 64. Why does it read 0?", "the bits flip one by one", "1.2", "Why This Parking Sensor Saw a Wall That Wasn't There #shorts", "The danger of a ripple counter, and the cure.",
 [pic("121", "hook", {}, its=[{"at": "0.1", "cm": 128}, {"at": "0.2", "cm": 64}, {"at": "1.1", "cm": 64, "bad": 1}]), dict(k="txt", y=-1.6, h=0.7, v=[["128 clocks = 128 cm", "0.1", "dec"], ["closer: 64 cm", "0.2", "dec"], ["suddenly: 0 cm!", "1.1", "red"], ["63, 62, 60, 56, 48, 32, 0, 64", "1.2", "red"], ["ripple: one after the other", "2.1", "red"], ["one clock for all of them", "3.1", "bin"], ["all flip together: synchronous", "3.2", "bin"]])],
 "The parking sensor sends out a sound, and a counter counts until it comes back. |One hundred twenty eight clocks: one hundred twenty eight centimeters. |Closer: sixty four.",
 "|And suddenly it reads zero! The car brakes hard, for nothing. |Because from sixty three to sixty four, all seven bits must flip, and in this counter, they flip one after the other.",
 "|The first one wakes the second, the second one wakes the third. In between, you can read wrong numbers, even a zero.",
 "The cure: |give all flip-flops the same clock. |Then they all flip at the same moment, and nobody can read nonsense. That's a synchronous counter.", tags=("parking sensor", "car", "ultrasonic", *T), acc="red")
S.save()
