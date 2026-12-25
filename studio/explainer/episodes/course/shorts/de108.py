from tallkit import *
S = Shorts(__file__, "de108_sr_to_d_t_jk"); T = ("sr flip flop", "flip flop conversion",)
S.add("button", "One button for on and off", "The same press, the opposite. Who decides?", "the lamp's own bit", "2.1", "How Can One Button Switch On and Off? #shorts", "Two AND gates tell the flip-flop what to do.",
 [pic("108", "hook", {}, steps=["0.1", "0.2", "1.2", "1.3"], show="1.1"), dict(k="txt", y=-1.6, h=0.7, v=[["green: on", "0.1", "bin"], ["red: off", "0.2", "red"], ["only one button", "1.1", "soft"], ["press: on", "1.2", "bin"], ["press again: off!", "1.3", "red"], ["is it off? then S = 1", "2.1", "bin"], ["is it on? then R = 1", "2.2", "red"], ["S = T · Q̅,   R = T · Q", "3.1", "dec"]])],
 "This machine has two buttons. |Green, and it runs. |Red, and it stops. Very clear.",
 "|But your lamp has only one button. |You press, and it goes on. |You press the same button again, and it goes off! Who decides?",
 "The lamp itself! |If it's off, your press goes to the wire for on. |If it's on, your press goes to the wire for off.",
 "|So you need only two AND gates. Each one looks at your finger, and at the lamp. The same finger, the same place, and still the opposite happens. That's a small brain with one bit.", tags=("light switch", "relay", *T), acc="dec")
S.save()
