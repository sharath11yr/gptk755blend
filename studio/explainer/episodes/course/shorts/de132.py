from tallkit import *
S = Shorts(__file__, "de132_analog_to_digital"); T = ("analog to digital converter", "adc", "arduino",)
S.add("guess", "I find your number in 10 questions", "0 to 1,023: how many questions?", "only 10", "2.2", "I Can Guess Your Number With 10 Questions #shorts", "Your phone plays this game thousands of times a second.",
 [pic("132", "hook", {}, steps=["0.1", "1.1", "1.2", "1.3", "1.4", "1.5", "1.6", "2.1", "2.1", "2.2"], show="3.1"), dict(k="txt", y=-1.9, h=0.62, v=[["512 or more? yes", "0.1", "bin"], ["768 or more? no", "1.1", "red"], ["640? yes", "1.2", "bin"], ["704? no", "1.3", "red"], ["672? yes", "1.4", "bin"], ["688? no", "1.5", "red"], ["680? yes", "1.6", "bin"], ["684? no.  682? yes", "2.1", "dec"], ["683? yes. It's 683!", "2.2", "bin"], ["1010101011 = 683", "3.1", "bin"], ["exactly how an Arduino measures", "3.2", "oct"]])],
 "Think of a number between zero and one thousand twenty three. |Is it five hundred twelve, or more? Yes.",
 "|Seven hundred sixty eight, or more? No. |Six hundred forty? Yes. |Seven hundred four? No. |Six hundred seventy two? Yes. |Six hundred eighty eight? No. |Six hundred eighty? Yes.",
 "|Six hundred eighty four? No. Eighty two? Yes. |Six hundred eighty three? Yes! That's your number.",
 "|Now write a one for every yes, and a zero for every no. That's your number in binary! |And your Arduino measures a voltage in exactly this way, thousands of times in a second.", tags=("guessing game", "sar adc", "binary search", *T), acc="bin")
S.save()
