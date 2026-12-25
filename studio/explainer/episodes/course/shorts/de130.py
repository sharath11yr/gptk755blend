from tallkit import *
S = Shorts(__file__, "de130_asynchronous_circuits"); T = ("asynchronous circuit", "sequential circuit",)
S.add("wave", "50,000 people, and no boss", "Who starts the wave in a stadium?", "your neighbor", "1.1", "The Stadium Wave Works Without Any Clock #shorts", "And some chips do, too: asynchronous circuits.",
 [pic("130", "hook", {}, go="0.1", show="1.2"), dict(k="txt", y=-1.6, h=0.7, v=[["nobody gives a sign", "0.1", "soft"], ["my neighbor stands? me, too!", "1.1", "dec"], ["20 seats in a second", "1.2", "bin"], ["normal chip: a drum for all", "2.1", "oct"], ["all wait for the slowest one", "2.2", "red"], ["no clock: only the neighbor", "3.1", "bin"], ["nothing to do: it sleeps", "3.2", "bin"]])],
 "Fifty thousand people in a stadium, and |nobody gives a sign. Still, a wave runs around!",
 "Everybody follows one simple rule: |when my neighbor stands up, I stand up, too. |Scientists have measured it: about twenty seats every second.",
 "A normal chip works in another way. |It has a clock, like a drum for everybody. |And all of them must wait for the slowest one.",
 "But you can build a circuit like the wave, too. |No clock, every part just looks at its neighbor. |It's asynchronous. If there's nothing to do, it sleeps, and that saves the battery.", tags=("stadium", "football", "mexican wave", *T), acc="dec")
S.save()
