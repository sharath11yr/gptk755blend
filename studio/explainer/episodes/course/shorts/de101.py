from tallkit import *
S = Shorts(__file__, "de101_sr_flip_flop"); T = ("sr flip flop", "flip flop", "memory",)
S.add("fridge", "Why your fridge isn't always humming", "4 °C: is the motor on or off?", "it depends on before", "2.1", "Why Your Fridge Hums Only Sometimes #shorts", "Two limits and a memory: an SR flip-flop in your kitchen.",
 [pic("101", "hook", {}, steps=["1.1", "1.2", "2.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["some minutes on, then quiet", "0.1", "soft"], ["6 °C: too warm, on (S)", "1.1", "red"], ["3 °C: cold enough, off (R)", "1.2", "bin"], ["between them: remember!", "2.1", "dec"], ["cooling at 4 °C? go on", "2.2", "bin"], ["only one limit: click click click", "3.1", "red"]])],
 "Listen to your fridge at night. |The motor hums for some minutes, and then it's quiet for a long time. Why?",
 "It has two limits. |At six degrees, it's too warm, and the motor starts. |At three degrees, it's cold enough, and the motor stops.",
 "|And at four degrees? Nobody says anything, so the fridge remembers what it was doing. |Was it cooling? It goes on. Was it quiet? It stays quiet.",
 "|With only one limit, the motor would switch on and off every second, and break soon. One command for on, one for off, and a memory: that's an S R flip-flop, in your kitchen.", tags=("refrigerator", "thermostat", "hysteresis", *T), acc="dec")
S.save()
