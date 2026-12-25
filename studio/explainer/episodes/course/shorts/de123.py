from tallkit import *
S = Shorts(__file__, "de123_ring_counter"); T = ("ring counter", "counter", "shift register",)
S.add("engine", "The counter that knows no numbers", "4 cylinders, 1 spark. Who's next?", "one 1 walks in a circle", "1.1", "How an Engine Knows Which Cylinder Is Next #shorts", "The simplest counter in the world: a ring counter.",
 [pic("123", "hook", {}), dict(k="txt", y=-1.6, h=0.7, v=[["never at the same time!", "0.1", "red"], ["1000 0100 0010 0001", "1.1", "bin"], ["order: 1, 3, 4, 2", "1.2", "dec"], ["only the wires are crossed", "1.3", "oct"], ["before: a turning arm", "2.1", "soft"], ["4 flip-flops = 4 steps", "3.1", "dec"], ["no gates: very fast", "3.2", "bin"]])],
 "An engine has four cylinders, and a spark must light the fuel in each of them. |But never at the same time!",
 "Look at the four flip-flops on top. |One single one walks in a circle. |The order of the sparks looks strange: one, three, four, two. |But that's easy, somebody only crossed the wires.",
 "|In old cars, a turning arm did this job. It got dirty, and it wore out. Here, nothing moves, only a bit.",
 "This is called a ring counter. |Four flip-flops make four steps. It doesn't know any numbers, it only knows who's next. |And because it needs no gates, it's very, very fast.", tags=("engine", "car", "spark plug", *T), acc="red")
S.save()
