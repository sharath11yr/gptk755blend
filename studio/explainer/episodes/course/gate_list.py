"""Writes publish_gate.json. One line per question: file, title, description, tags, thumbnail (scene, white word, yellow word). "| GATE Digital Q<n>" is added to the title."""
import json, pathlib
P = pathlib.Path(__file__).with_name("publish_gate.json"); old = {x["ep"]: x for x in json.loads(P.read_text())}
END = " Slowly, step by step, with pictures. At the end: the fast way for the exam, the traps, more examples and practice questions."
L = [
 ("gq002_base3_to_hex", "GATE 2021 Solved: 210 in Base 3 to Hexadecimal", "A real GATE 2021 question (1 mark): a number in base 3 is 210, what is it in hexadecimal? We count it with balls, pack the balls again in sixteens, and see why the three wrong answers are traps.", ["base 3 to hexadecimal", "number system gate questions", "radix conversion"], ("pack", "BASE 3", "TO HEX")),
 ("gq003_base4_to_base5", "GATE 2023 Solved: 132 in Radix 4 to Radix 5", "A real GATE 2023 question (1 mark): 132 in radix 4, what is it in radix 5? First count, then pack again.", ["radix 4 to radix 5", "number system gate questions", "base conversion"], ("pack", "BASE 4", "TO BASE 5")),
 ("gq004_224_in_base5", "GATE 2024 Solved: Which Numbers Equal 224 in Base 5?", "A real GATE 2024 question with more than one right answer (MSQ): which numbers are equal to 224 in radix 5? One number with four faces.", ["gate msq", "number system gate questions", "radix 5"], ("ab", "ONE NUMBER", "4 FACES")),
 ("gq005_hex_to_octal", "GATE 2017 Solved: Hex BCA9 to Octal in 10 Seconds", "A real GATE 2017 question (1 mark): BCA9 in hexadecimal, what is it in octal? Open in groups of 4 bits, close in groups of 3 bits, always from the right side.", ["hexadecimal to octal", "number system gate questions", "hex to octal conversion"], ("close", "HEX", "TO OCTAL")),
 ("gq006_unknown_base", "GATE 2014 Solved: Find the Base, 312 / 20 = 13.1", "A real GATE 2014 question (1 mark): in which base is 312 / 20 = 13.1 correct? We find the secret base like a detective, in two ways.", ["find the base gate", "unknown radix", "number system gate questions"], ("hook", "FIND", "THE BASE")),
 ("gq007_two_unknowns", "GATE 2014 Solved: 123 in Base 5 = x8 in Base y", "A real GATE 2014 question (1 mark): 123 in base 5 equals x8 in base y. How many solutions are possible? We lay 30 balls in full rows and see all of them.", ["unknown radix", "number of solutions gate", "number system gate questions"], ("check", "HOW MANY", "SOLUTIONS?")),
 ("gq008_fff5", "GATE 2016 Solved: 1111 1111 1111 0101 in Decimal", "A real GATE 2016 question (1 mark): sixteen bits in 2's complement, what is the number in decimal? First the idea on a circle of numbers, then the method, then the fast way.", ["2's complement to decimal", "signed numbers gate questions", "twos complement"], ("circle", "2'S", "COMPLEMENT")),
]
out = [old["gq001_t_and_d_in_a_circle"]]
for i, (ep, t, d, tags, (sc, a, b)) in enumerate(L):
    n = i + 2; assert ep == ep.strip() and ep.startswith(f"gq{n:03}_"), ep; t = f"{t} | GATE Digital Q{n}"; assert len(t) <= 100, (len(t), t)
    out.append(dict(ep=ep, n=n, ready=True, title=t, desc=d + END, tags=["gate digital electronics", *tags, "gate previous year questions", "gate ece", "gate cse"], thumb=dict(scene=sc, lines=[a, b], scale=0.9, y=11)))
P.write_text("[\n " + ",\n ".join(json.dumps(x, ensure_ascii=False) for x in out) + "\n]\n"); print(len(out), "questions")
