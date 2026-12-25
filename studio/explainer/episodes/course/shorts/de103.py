from tallkit import *
S = Shorts(__file__, "de103_jk_flip_flop"); T = ("jk flip flop", "flip flop",)
S.add("pong", "A video game without a program", "The ball hits the edge. And now?", "it flips the direction", "1.3", "This Video Game Had No Processor at All #shorts", "One word was enough: the opposite.",
 [pic("103", "hook", {}, steps=["1.1", "1.3", "2.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["1972: no processor inside!", "0.1", "red"], ["it hits the edge: up", "1.1", "dec"], ["it doesn't ask where it came from", "1.2", "soft"], ["the other edge: down", "1.3", "dec"], ["“the opposite!”", "2.1", "bin"], ["J: write 1,   K: write 0", "3.1", "oct"], ["J and K: flip!", "3.2", "bin"]])],
 "Nineteen seventy two, one of the first video games in the world. Two paddles and a ball. |And no processor inside, not one line of program!",
 "How does the ball turn around? |It hits the edge, and now it must go up. |The machine doesn't ask, which way it was going. |It hits the other edge, and now it goes down.",
 "|It only says one word: the opposite!",
 "For this, you need a memory that can flip. |With J, you write a one. With K, you write a zero. |And with both together, it turns its own bit around. That's the J K flip-flop.", tags=("pong", "atari", "video game history", *T), acc="red")
S.save()
