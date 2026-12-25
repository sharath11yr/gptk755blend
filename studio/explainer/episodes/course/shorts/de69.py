from tallkit import *
S = Shorts(__file__, "de69_half_adder"); T = ("half adder", "binary addition",)
S.add("kitchen", "The computer from a kitchen table", "1 + 1 = ? Two lamps.", "left lamp on: 10", "2.1", "He Built a Calculator Out of a Tin Can #shorts", "Model K. The K means kitchen.",
 [pic("69", "hook", {}, st=[{"at": "1.1", "v": "10"}, {"at": "1.2", "v": "01"}, {"at": "2.1", "v": "11"}]), dict(k="txt", y=-1.6, h=0.7, v=[["1937, at a kitchen table", "0.1", "soft"], ["1 + 0 = 01", "1.1", "dec"], ["0 + 1 = 01", "1.2", "dec"], ["1 + 1 = 10", "2.1", "bin"], ["right lamp: XOR", "3.1", "oct"], ["left lamp: AND", "3.2", "bin"], ["a half adder!", "3.3", "bin"]])],
 "|In nineteen thirty seven, George Stibitz sits at his kitchen table, with a piece of wood, two lamps, a tin can, and two relays. A relay is a switch that's moved by a magnet.",
 "|He presses the first strip. The right lamp shines. |Only the second strip: the right lamp again.",
 "|And now both together. The left lamp! One zero: that's two. This little board can add.",
 "|The right lamp shines if the inputs are different: an XOR. |The left lamp shines if both are there: an AND. |Two gates, and you've got a half adder. They called it Model K. K, like kitchen.", tags=("george stibitz", "history", "relay", *T), acc="dec")
S.save()
