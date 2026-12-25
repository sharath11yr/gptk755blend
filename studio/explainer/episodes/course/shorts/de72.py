from tallkit import *
S = Shorts(__file__, "de72_full_subtractor"); T = ("full subtractor", "binary subtraction",)
S.add("robot", "How a robot sees in the dark", "Start 5, back at 12. How far?", "7 ns = about 1 meter", "2.2", "How Your Robot Vacuum Sees a Wall in the Dark #shorts", "A flash of light, a clock, and one subtraction.",
 [pic("72", "hook", {}, steps=["1.1", "1.2", "2.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["no camera, no lamp", "0.1", "soft"], ["a flash: the clock says 5", "1.1", "dec"], ["it comes back: 12", "1.2", "dec"], ["12 − 5 = 7 billionths of 1 s", "2.1", "bin"], ["2.1 m there and back: 1 m", "2.2", "bin"], ["1100 − 0101 = 0111", "3.1", "oct"], ["one column = full subtractor", "3.2", "oct"]])],
 "This robot finds its way through your room, even in the dark. |How does it do it?",
 "|It sends out a flash of light, and looks at its clock: five. |The light hits the wall, and comes back. The clock says twelve.",
 "|Twelve minus five: the light needed seven billionths of a second. |That's two meters, there and back. So the wall is one meter away!",
 "But for that, the robot needs a machine that can subtract. |Twelve minus five, bit by bit. |Every column is one full subtractor. It does this thousands of times in every second.", tags=("lidar", "robot vacuum", "robot", *T), acc="red")
S.save()
