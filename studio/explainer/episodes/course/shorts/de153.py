from tallkit import *
S = Shorts(__file__, "de153_modulation"); T = ("modulation", "antenna", "communication",)
S.add("tall", "An antenna, 25 kilometers high", "To send your voice: how long is the antenna?", "25 km!", "1.1", "Without This Trick, Your Phone Would Be 25 km High #shorts", "Your voice travels like a passenger: modulation.",
 [pic("153", "hook", {}, steps=["0.1", "1.1", "2.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["Mount Everest: 9 km", "0.1", "soft"], ["your antenna: 25 km!", "1.1", "red"], ["length = wave ÷ 4", "1.2", "dec"], ["in your phone: 3 cm", "2.1", "bin"], ["your voice only travels with it", "2.2", "oct"], ["higher, wider or turned: a bit", "3.1", "dec"], ["ASK, FSK, PSK", "3.2", "bin"]])],
 "Your phone wants to send your voice through the air, just as it is. How long must the antenna be? |Here's the highest mountain of the world.",
 "|And here's your antenna: twenty five kilometers high! |Because an antenna should be about a quarter of the wave, and the waves of a voice are very, very long.",
 "|But the one in your phone is only three centimeters long. So the phone doesn't send your voice at all! |It sends a very fast wave, and your voice only travels with it, like a passenger.",
 "How does a bit get on a wave? |Make the wave higher, make it faster, or turn it around. |That's called modulation. Without it, there's no radio, no Wi-Fi and no phone.", tags=("radio", "wifi", "antenna", *T), acc="red")
S.save()
