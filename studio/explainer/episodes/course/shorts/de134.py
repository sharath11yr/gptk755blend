from tallkit import *
S = Shorts(__file__, "de134_adc_dac_chips"); T = ("dac", "laser show", "digital to analog converter",)
S.add("laser", "One dot draws a star", "A laser is only one dot. How?", "two mirrors, two DACs", "1.2", "How a Laser Draws a Star in the Air #shorts", "Numbers move two mirrors, and your eye does the rest.",
 [pic("134", "hook", {}, go="1.1", fast="2.1"), dict(k="txt", y=-1.6, h=0.7, v=[["stars and names in the smoke", "0.1", "soft"], ["mirror 1: left and right", "1.1", "dec"], ["mirror 2: up and down", "1.2", "oct"], ["fast: a star stands still!", "2.1", "bin"], ["a point = 2 numbers", "3.1", "dec"], ["DAC → voltage → mirror", "3.2", "bin"]])],
 "At a concert, a laser writes |stars and names into the smoke. But a laser can only make one single dot! So how does it draw?",
 "Here's the secret: two little mirrors. |One moves the dot left and right. |The other one moves it up and down.",
 "|Now fast, many thousand points in a second. And your eye sees a star that stands still!",
 "And who moves the mirrors? |For every point, there are two numbers in the memory. |Two D A C chips turn them into two voltages, and the mirrors follow. So a program can paint in the air.", tags=("concert", "laser", *T), acc="bin", letterA="gate")
S.save()
