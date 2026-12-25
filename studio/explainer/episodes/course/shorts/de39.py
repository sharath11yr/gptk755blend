from tallkit import *
S = Shorts(__file__, "de39_xnor_gate"); T = ("xnor gate", "logic gates")
S.add("gps", "A satellite, hidden in the noise", "Is it the same? Shift, and ask again", "almost all the same: found!", "2.1", "How Your Phone Finds a Satellite in the Noise #shorts", "It shifts its own copy, and counts what's the same.",
 [pic("39", "hook", {}, steps=["0.1", "0.2"], off="1.1"), pic("39", "gps", {}, at="1.1", steps=["1.2", "1.3", "2.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["20,000 km away", "0.1", "soft"], ["weaker than the noise", "0.2", "red"], ["the phone knows the code", "1.1", "dec"], ["half the same: only luck", "1.2", "soft"], ["one step to the left …", "1.3", "dec"], ["almost all the same!", "2.1", "bin"], ["how far we shifted = time", "3.1", "oct"], ["time → distance → you", "3.2", "bin"]])],
 "Your phone listens to satellites, |twenty thousand kilometres away. |The signal is so weak that it's hidden under the noise. How can the phone find it?",
 "|Every satellite repeats its own code, and the phone has a copy of it. It compares them, bit by bit. |Half of them are the same. That's only luck. |So it moves the copy by one step, and counts again.",
 "And again, and again. |Suddenly, almost everything is the same. Found!",
 "|How far it had to shift, tells the phone how long the signal was on its way. |And from this, it calculates where you are. One question, millions of times: is it the same?", tags=("gps", "satellite", "navigation", *T), acc="bin")
S.add("wifi", "Everyone hears your message", "One packet, many phones. For whom?", "48 bits must be the same", "2.2", "Every Phone in the Room Hears Your Wi-Fi #shorts", "But only one of them opens the packet.",
 [pic("39", "forme", {}, steps=["0.1", "1.1", "2.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["it arrives at all phones!", "0.1", "red"], ["compare the address", "1.1", "dec"], ["one XNOR for every bit", "1.2", "dec"], ["all the same: open it", "2.1", "bin"], ["real address: 48 bits", "2.2", "oct"], ["one bit differs: throw it away", "3.1", "red"]])],
 "Your router sends a packet for your phone. But a radio wave can't go to only one phone. |It arrives at all phones in the room!",
 "So how does your phone know that it's the right one? |It compares the address in the packet with its own address. |There's one XNOR gate for every bit, and it asks: are these two the same?",
 "|Only if every bit is the same, the phone opens the packet. |A real address has forty eight bits.",
 "|If only one bit is different, the phone throws the packet away. It happens many times a second, and you never notice it.", tags=("wifi", "mac address", "network", *T), acc="bin")
S.add("digit", "Which number is this?", "1, 3 or 8? Count the same pixels", "31 of 35: it's a 3", "2.1", "How a Simple Machine Reads Your Handwriting #shorts", "Compare every pixel, and count what's the same.",
 [pic("39", "digit", {}, steps=["1.1", "1.2", "1.3", "2.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["not written perfectly", "0.1", "soft"], ["with the 1: 22 the same", "1.1", "soft"], ["with the 3: 31 the same", "1.2", "dec"], ["with the 8: 27 the same", "1.3", "soft"], ["the biggest one wins", "2.1", "bin"], ["AI with XNOR: 32 × less memory", "3.1", "oct"]])],
 "Somebody has written a number, |but not very well. How can a simple machine read it?",
 "It has a picture of every number, and it compares them, pixel by pixel. |With the one, twenty two pixels are the same. |With the three, thirty one. |With the eight, twenty seven.",
 "|The biggest number wins. So it's a three, even with some mistakes!",
 "Every comparison is only one XNOR gate: is it the same? |In twenty sixteen, researchers built a neural network like that. Its numbers need thirty two times less memory, so it can run in small devices.", tags=("ai", "handwriting", "neural network", *T), acc="dec")
S.save()
