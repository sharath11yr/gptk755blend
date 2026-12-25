from tallkit import *
S = Shorts(__file__, "de120_ripple_counter"); T = ("ripple counter", "counter", "binary",)
S.add("marbles", "Marbles that count in binary", "No battery, no chip. Can it count?", "yes: 1, 2, 3, 4 …", "1.2", "Marbles That Count in Binary #shorts", "A toy from the sixties explains the ripple counter.",
 [pic("120", "hook", {}, go="0", per=70), dict(k="txt", y=-1.6, h=0.7, v=[["a wooden board, 4 switches", "0.1", "soft"], ["every marble turns the first one", "1.1", "dec"], ["read the bits: 1, 2, 3 …", "1.2", "bin"], ["1 → 0: it rolls on", "2.1", "red"], ["that's the carry!", "2.2", "bin"], ["your watch: 32,768 ticks", "3.1", "oct"], ["15 switches → 1 second", "3.2", "oct"]])],
 "This is |a wooden board with four small switches, and marbles. No battery, no wire, no chip.",
 "|Every marble that falls in at the top turns the first switch. |And now read the numbers below: one, two, three, four. The marbles are counting, in binary!",
 "The trick: |when a switch goes from one back to zero, the marble rolls on, |and turns the next one, too. That's a carry.",
 "Exactly the same happens in your watch. |A small crystal swings thirty two thousand, seven hundred sixty eight times in a second. |Fifteen flip-flops in a row, and at the end, there's one tick for every second.", tags=("marble machine", "toy", "watch", *T), acc="dec")
S.save()
