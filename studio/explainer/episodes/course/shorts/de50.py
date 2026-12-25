from tallkit import *
S = Shorts(__file__, "de50_de_morgan"); T = ("de morgan", "boolean algebra",)
S.add("dog", "The guard was wrong", "“No dogs AND cats.” Only a dog?", "allowed!", "1.2", "This Pool Sign Has a Mistake. Can You See It? #shorts", "De Morgan's law, on a sign at a swimming pool.",
 [pic("50", "hook", {}, steps=["0.2", "1.1", "2.1"]), dict(k="txt", y=-1.6, h=0.7, v=[["no dogs AND cats!", "0.1", "red"], ["“I have only a dog”", "0.2", "dec"], ["the sign forbids both together", "1.1", "soft"], ["only a dog: allowed!", "1.2", "bin"], ["no dogs OR cats", "2.1", "bin"], ["NOT (A OR B)", "2.2", "dec"], ["= NOT A  AND  NOT B", "2.3", "bin"], ["break the line, change the sign", "3.1", "oct"]])],
 "A sign at a swimming pool says: |no dogs and cats! |Then somebody comes in with a dog, and the guard says: you can't read!",
 "But the guest is right. |The sign only forbids both together: a dog and a cat. |This is only a dog, so it's allowed!",
 "To keep out both of them, you must write: |no dogs or cats. |Not, dog or cat, |is the same as: no dog, and no cat.",
 "That's De Morgan's law, and exams love it. |Break the long line in the middle, and change the sign below it: or becomes and, and becomes or.", tags=("puzzle", "exam", "english", *T), acc="red", letterA="gate")
S.save()
