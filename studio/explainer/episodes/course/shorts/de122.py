from tallkit import *
S = Shorts(__file__, "de122_mod_n_and_decade_counters"); T = ("counter", "mod counter", "digital clock",)
S.add("sixty", "The number nobody has ever seen", "12:59:59, and then?", "12:59:60!", "1.1", "Your Clock Shows 60, and You've Never Seen It #shorts", "Only for a few billionths of a second, every minute.",
 [pic("122", "hook", {}, slow="1.1", hold=700), dict(k="txt", y=-1.6, h=0.7, v=[["one o'clock, of course?", "0.1", "soft"], ["stop! 100 million times slower", "1.1", "red"], ["60 is really there!", "1.2", "red"], ["60 = 6 and 0,  6 = 110", "2.1", "dec"], ["two 1s → AND → back to 0", "2.2", "bin"], ["it needs a few nanoseconds", "2.3", "oct"], ["stop at 10? 24? just move it", "3.1", "bin"]])],
 "Twelve fifty nine, fifty seven. Fifty eight. Fifty nine. And now? |One o'clock, of course.",
 "|Stop! I've made the time slower, a hundred million times. |And look: sixty! Many digital clocks really show this impossible number, once in every minute.",
 "Why? The counter must see the sixty, to know that it's time to go back. |The six has two ones. |An AND gate catches them, and pushes everything to zero. |That takes a few billionths of a second.",
 "|And with the same trick, you can stop a counter wherever you want: at ten, at twelve, or at twenty four.", tags=("clock", "mod 60", "exam", *T), acc="dec")
S.save()
