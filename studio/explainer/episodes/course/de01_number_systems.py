"""Digital Electronics 01 - Number systems. Writes de01_number_systems.json.  "|" = animation cue on the next word."""
import json, pathlib
E, CH = [], {"title": "", "hook": "", "quantity": "What is a number system?", "decimal": "Decimal: base 10", "place": "Place value", "switch": "Why computers use binary",
  "binary": "Binary: base 2", "octal": "Octal: base 8", "hex": "Hexadecimal: base 16", "base": "Why we write the base", "device": "Real example 1: a temperature sensor", "colour": "Real example 2: every colour on your screen", "recap": "Recap"}
def B(scene, say, cap=""): E.append(dict(scene=scene, say=" ".join(say.split()), cap=cap))
B("hook", "Look at this little display. |It says twenty five degrees. But here is something strange. |Open the chip that sent this number, and you will not find a two anywhere. You will not find a five either.")
B("hook", "What you will find |is this. One, zero, zero, one, one, zero, one, one, zero. Only ones and zeros.")
B("hook", "And in the engineer's code, the same reading is written as |zero x, one three six. Some older systems would write it as |four six six. One reading, and so many ways to write it. Why would anybody do that? By the end of this video, you will know exactly why.")
B("title", "Hello, and welcome to Get Your Roots. This is digital electronics, from zero. And today we start with the very first topic. |Number systems.")
B("quantity", "Let us begin with something simple. |Here are some balls. Count them.")
B("quantity", "You said twelve. And you write it like this. |A one, and a two. But think about it. The balls do not know that they are twelve. Twelve is just the mark that we write for them.")
B("quantity", "Another person can write the same balls as |one one zero zero. Another one writes |one four. And another one writes just |the letter C. Nobody added a ball. Nobody removed a ball. The quantity is the same. Only the writing has changed.", "Same quantity, different writing")
B("quantity", "So that is our first definition. A number system is simply a way of writing a quantity, using a fixed set of symbols, and a rule.", "Number system = a fixed set of symbols + a rule")
B("decimal", "Now, which symbols do we use every day? |Zero, one, two, three, four, five, six, seven, eight, nine. Count the symbols. |There are ten of them.")
B("decimal", "That is why it is called decimal. Decem is the Latin word for |ten. And why did humans choose ten? Most probably, because |we have ten fingers. And fingers were the first calculator.", "Decem (Latin) = ten")
B("decimal", "Now, here is a question most students never ask. If ten is so important, why is there no single symbol for ten? Watch the meter. |Seven. |Eight. |Nine. Now we have used every symbol. There is nothing left.")
B("decimal", "So the wheel |goes back to zero, and it pushes the next wheel by one. One, zero. That is what ten really is. It means |one full round, and zero extra. Remember this, because every number system works in exactly the same way.", "Symbols finished? Go back to 0 and carry 1")
B("place", "Now look at the number |three hundred and forty five. We can read it in one second. But what are the digits really saying?")
B("place", "The five is sitting in the |units place. So it means five single cubes. The four is in the |tens place. So it means four sticks of ten. And the three is in the |hundreds place. Three plates, with a hundred cubes each.")
B("place", "Every time you move one step to the left, the weight becomes |ten times bigger. One, ten, hundred. In powers, that is |ten power zero, ten power one, ten power two.")
B("place", "And here is a doubt that many of you have. Why does it start from |power zero, and not from power one? Because the first place must count single things. And ten power zero |is one. If we started from power one, the smallest thing we could count would be ten.", "10⁰ = 1, so the first place counts single things")
B("place", "That ten, the number of symbols, is called the |base, or the radix. Change the base, and you get a new number system. That is the whole secret.", "Base (radix) = how many symbols you have")
B("place", "And what if there is a point? Like |three hundred and forty five, point two six. Moving left makes the weight ten times bigger. So moving right makes it ten times smaller. After one comes |one tenth, and then one hundredth. In powers, |ten power minus one, and ten power minus two. The same rule, in every number system.", "Left: 10 times bigger. Right: 10 times smaller.")
B("switch", "So why does a computer not use base ten, like us? Let us go inside. A processor is made of |transistors. Millions, sometimes billions of them. And in a digital chip, each transistor works like |a tiny switch.")
B("switch", "When the switch is |on, current flows. We call it one. When it is |off, no current flows. We call it zero.")
B("switch", "But wait. A wire can carry any voltage. Then why not use |ten voltage levels, one for each digit? Good question. Let us try it. We have three point three volts, and we cut it into ten levels. Each level is only about |one third of a volt.", "3.3 V ÷ 10 levels = 0.33 V each")
B("switch", "Now a motor starts nearby, and |a little noise enters the wire. The signal jumps, and |the five becomes a six. Imagine if that was your bank balance.", "Small noise → wrong digit")
B("switch", "Now keep only two levels. |Low means zero. |High means one. And a big empty gap between them. The same noise comes again, |and nothing happens. The one is still a one.", "Same noise → no error")
B("switch", "So binary was not chosen because it is clever. It was chosen because it is |safe. Bi means two. Two symbols, zero and one. And each one is called |a bit, short for binary digit.", "Bit = binary digit")
B("binary", "Let us count in binary, with the same meter. But now every wheel has only |two symbols. Zero. |One. And already, we have nothing left.")
B("binary", "So the wheel goes back to zero, and pushes the next one. |One zero. Please do not read it as ten. It is |two. Then |one one, which is three. And then, both wheels roll over. |One zero zero. That is four.")
B("binary", "Because the base is two, the weights are powers of two. |One. |Two. |Four. |Eight. Each place is double the place before it.", "Each place is double the one before")
B("binary", "So what is |one one zero one? Just add the weights where you see a one. |Eight, plus |four, plus |one. That is |thirteen.")
B("binary", "Eight bits together are called |a byte. The biggest value is when all of them are one. And that is |two hundred and fifty five. This is why you see two hundred and fifty five everywhere in electronics.", "1 byte = 8 bits = 0 to 255")
B("binary", "Two words you must know for exams. The bit with the biggest weight, on the left side, is called |M S B. The most significant bit. And the bit with the smallest weight, on the right side, is |L S B. The least significant bit. Change the L S B, and the value changes by only one. Change the M S B, and it changes by |one hundred and twenty eight.")
B("octal", "Now the machine is happy. But you are not. Look at |this number. One one zero, one one one, one zero one. Nine bits. Look away, and try to write it again. Most people |make a mistake. And real registers have thirty two bits, not nine.")
B("octal", "The computer does not need anything else. We need something shorter, for human eyes. So engineers did a smart thing. They cut the bits into |groups of three.", "Octal is for people, not for the machine")
B("octal", "Why three? Because three bits can make exactly |eight patterns. From zero zero zero, to one one one. That is zero to seven. Eight patterns, |eight symbols. Nothing is wasted.", "2 × 2 × 2 = 8 patterns")
B("octal", "And that is where the name comes from. Octa means |eight. An octagon has eight sides. The octal system has eight symbols, zero to seven. There is |no eight, and no nine, in octal.", "Octa (Greek) = eight")
B("octal", "Let us convert. Inside each group, the weights are |four, two, one. First group. |Four plus two. Six. Second group. |Four plus two plus one. Seven. Third group. |Four plus one. Five. So our nine bits become |six seven five. No division, and no calculator.")
B("octal", "Going back is even easier. Take |two six in octal. Each digit opens into three bits. |Two becomes zero one zero. |Six becomes one one zero. Join them, and that is your binary.", "One octal digit ↔ three bits")
B("octal", "And one common mistake. Always make the groups |from the right side. If the left group is short, |just add a zero in front. A zero in front never changes a number. But if you start |from the left, you get five two. And that is wrong.", "Group from the right, always")
B("octal", "Is octal still used? Yes. In Linux, |seven five five sets who can read, write, and run a file. Seven is |one one one. Read, write and run, all on. Five is |one zero one. Read and run, but no write.", "chmod 755")
B("hex", "So if octal is good, why do we need hexadecimal? Because of |the byte. A byte has eight bits. Try to cut it into threes. |Three, three, and only two. It does not fit. Now cut it into |fours. Four, and four. Perfect.", "8 bits ÷ 4 fits. 8 bits ÷ 3 does not.")
B("hex", "Four bits make |sixteen patterns, so we need sixteen symbols. But we only have ten digits. After nine, what do we write? We cannot write ten, because ten is two digits. So we borrow letters. |The letter A is ten. |B is eleven. |C is twelve. |D is thirteen. |E is fourteen. And |F is fifteen.")
B("hex", "Now take this byte. |One one zero one. That is |eight, plus four, plus one. Thirteen. And thirteen is |D. Then zero one one zero. That is |four plus two. |Six. So the full byte is just |D six.")
B("hex", "Eight bits became two symbols. So |thirty two bits become only eight symbols. This is why memory addresses, colour codes, and chip registers are written in hex. And the |zero x in front? It has no value. It only says, what follows is hex.", "32 bits → 8 hex digits")
B("base", "One more thing, before the real examples. Look at this. |One, zero. How much is it? You cannot say it yet, because it depends on the system. |In decimal, it is ten balls. |In binary, the same one zero is only two balls. |In octal, it is eight. |And in hex, it is sixteen.", "Same writing, different quantity")
B("base", "So we write |the base, as a small number at the bottom. Now nobody can make a mistake. In code, you cannot write small numbers at the bottom. So there, |zero b in front means binary, and zero x means hex.", "Always write the base")
B("device", "Now let us see all of this in a real circuit. This is an |L M thirty five temperature sensor, connected to an E S P thirty two. The room is at |twenty five degrees.")
B("device", "This sensor gives ten millivolts for every degree. So twenty five degrees becomes |zero point two five volts. This is still analog. The processor cannot store a voltage like this.", "LM35: 10 mV per °C → 0.25 V")
B("device", "So the signal goes into the |ADC, the analog to digital converter. Take an ideal twelve bit ADC, with a three point three volt reference. Zero point two five, divided by three point three, multiplied by four thousand and ninety five. The answer is |three hundred and ten.", "0.25 ÷ 3.3 × 4095 = 310")
B("device", "Inside the chip, that number is |one, zero, zero, one, one, zero, one, one, zero. Real voltages, sitting on real transistors. This is the only form that the hardware knows.", "Binary: the only form the hardware knows")
B("device", "When the engineer opens the debugger, the same bits are shown as |one three six, in hex. In octal, it would be |four six six. Easy to read, and easy to check.")
B("device", "And at the end, the program |does the maths, and sends the answer to the display in |decimal. Because you are a human, and you like ten symbols.")
B("device", "So remember this. |Binary is for the machine. |Octal and hex are for the engineer. And |decimal is for the user.")
B("colour", "Here is a second real example, and you are looking at it right now. Your screen. Every single dot on it is made of three small lights. |Red, |green, and |blue.")
B("colour", "The brightness of each light is stored in one byte. So it can go from zero, fully off, to two hundred and fifty five, fully on. Now let us mix them. |Red is full, two hundred and fifty five. |Green is about half, one hundred and twenty eight. |Blue is off, zero. And what your eye sees is |orange.", "One light = one byte = 0 to 255")
B("colour", "Now, how does a designer write this orange? In binary, it is twenty four bits. Nobody wants to read that. So they write it in hex, two symbols for each light. |F F, for two hundred and fifty five. |Eight zero, for one hundred and twenty eight. And |zero zero. This is the colour code that you see in every design app. And now, you can read it.")
DOUBTS = [
  ("does the computer use hex inside?", dict(type="leds", acc="dec", bits="00101111", on="0.1", text="2F", textAt="0.2"),
    ["Now let me clear the doubts that students usually have here. The first one. Does the computer change binary into hex inside? No. Inside, there are |only bits. On, and off. We read them in groups of four, and we call them |two F. Hex is only made for our eyes."]),
  ("is hex more accurate than binary?", dict(type="balance", acc="dec", left=dict(t="1111", sys="binary", color="bin"), right=dict(t="F", sys="hex", color="hex"), leftAt="0.1", rightAt="0.2", level="1.1"),
    ["The second doubt. Is hex more accurate, because it looks more modern? Let us put them on a balance. |One one one one, in binary. And |F, in hex.",
     "|They are exactly equal. Fifteen, and fifteen. It is the same quantity, only written with fewer symbols."]),
  ("can 129 be an octal number?", dict(type="tilerows", acc="dec", rows=[dict(label="octal digits", t=["0", "1", "2", "3", "4", "5", "6", "7"], color="oct", at="0.1", step=4), dict(label="is it octal?", t=["1", "2", "9"], color="oct", colors=[None, None, "red"], at="0.2", ok=False, okAt="0.3")]),
    ["And the last doubt. How do I know if a number can be octal? |These are all the digits that octal has. Zero to seven. Now look at |one, two, nine. The nine |does not exist there. So this can never be octal. It is a simple rule. The biggest digit is always one less than the base."])]
for i, (h, st, say) in enumerate(DOUBTS):
    CH[f"d{i + 1}"] = f"Common doubt: {h}"
    for x in say: B(f"d{i + 1}", x)
B("recap", "Let us put everything together. |Decimal, base ten. |Binary, base two. |Octal, base eight. Three bits for each symbol. |Hexadecimal, base sixteen. Four bits for each symbol. The same quantity, written in four ways.")
B("recap", "And now, it is your turn. |One zero one one zero one. Tell me its value in octal, in hex, and in decimal. Pause here, and try. Then write your answer in the comments.", "Write it in octal, hex and decimal")
B("recap", "In the next video, we will convert any number into any other system, step by step. And also, numbers with a point. This is Get Your Roots. See you there.", "Next: every conversion, step by step")
SETS = {"base": dict(type="tens", acc="dec", show="0.1", steps=["0.2", "0.3", "0.4", "0.5"], base="1.1", code="1.2"), "colour": dict(type="rgb", acc="hex", hex="FF8000", name="orange", lights=["0.1", "0.2", "0.3"], levels=["1.1", "1.2", "1.3"], mix="1.4", codes=["2.1", "2.2", "2.3"])}
ep = dict(id="de01", sets=SETS, title="Number Systems", chapters=CH, kokoro_voice="af_heart", speed=0.97, beats=E,
  early=["quantity", "decimal", "octal", "hex", "base", "recap", *[f"d{i + 1}" for i in range(len(DOUBTS))]])  # the first picture is on stage at once
SETS.update({f"d{i + 1}": x[1] for i, x in enumerate(DOUBTS)})
SETS["colour"]["pre"] = dict(type="dots", dots="+4.6")
p = pathlib.Path(__file__).with_suffix(".json"); p.write_text(json.dumps(ep, indent=1, ensure_ascii=False))
print(len(E), "beats", sum(len(b["say"].split()) for b in E), "words")
