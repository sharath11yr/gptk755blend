# GATE Digital Electronics: one question, one video

Real questions from the GeeksforGeeks quiz pages (2010 to 2026). Each answer is worked out again by us before the video is made. (picture) = the figure of the question is needed first.

## Number systems

1. GATE 2021: Let the representation of a number in base 3 be 210. What is the hexadecimal representation of the number? **Key: 15**
2. GATE 2023: A particular number is written as 132 in radix-4 representation. The same number in radix-5 representation is _____. **Key: 110**
3. GATE 2017: The representation of the value of a 16-bit unsigned integer X in hexadecimal number system is BCA9. The representation of the value of X in octal number system is **Key: 136251**
4. GATE 2024: Which of the following is/are EQUAL to 224 in radix-5 (i.e., base-5) notation ? **Key: 64 in radix-10 / 100 in radix-8 / 121 in radix-7**
5. GATE 2014: The base (or radix) of the number system such that the following equation holds is 312/20 = 13.1 is -------------- **Key: 5**
6. GATE 2014: Consider the equation (123) _ 5 = (x8) _ y with x and y as unknown. The number of possible solutions is __________. **Key: 3**
7. GATE 2010: P is a 16-bit signed integer. The 2's complement representation of P is (F87B)16. The 2's complement representation of 8*P is ? **Key: (C3D8) _ 16**

## Signed numbers and overflow

8. GATE 2016: The 16-bit 2’s complement representation of an integer is 1111 1111 1111 0101; its decimal representation is __________. **Key: -11**
9. GATE 2019: In 16-bit 2's complement representation, the decimal number -28 is: **Key: 1111 1111 1110 0100**
10. GATE 2025: The number −6 can be represented as 1010 in 4-bit 2's complement representation. Which of the following is/are CORRECT 2's complement representation(s) of −6 ? **Key: 1111 1010 in 8 bits / 1111 1111 1111 1010 in 16 bits**
11. GATE 2013: The smallest integer that can be represented by an 8-bit number in 2’s complement form is **Key: -128**
12. GATE 2016: Let X be the number of distinct 16-bit integers in 2’s complement representation. Let Y be the number of distinct 16-bit integers in sign magnitude representation. Then X… **Key: 1**
13. GATE 2019: Consider Z = X - Y, where X, Y and Z are all in sign-magnitude form. X and Y are each represented in n bits. To avoid overflow, the representation of Z would require a mi… **Key: n + 1 bits**
14. GATE 2022: Let R1 and R2 be two 4-bit registers that store numbers in 2's complement form. For the operation R1+R2 , which one of the following values of R1 and R2 gives an arithmet… **Key: R1 = 1100 and R2 = 1010**
15. GATE 2024: Consider a system that uses 5 bits for representing signed integers in 2's complement format. In this system, two integers A and B are represented as A=01010 and B=11010 … **Key: A - B**
16. GATE 2026: In a system, numbers are represented using 4- bit two's complement form. Consider four numbers N1 = 1011, N2 = 1101, N3 = 1010 and N4 = 1001 in the system. Which of the f… **Key: N2 + N3 / N1 + N4**
17. GATE 2026: Consider the 8-bit signed integers X, Y and Z represented using the sign-magnitude form. The binary representations of X and Y are as follows: X: 10110100 Y: 01001100 Whi… **Key: Z = X - Y / Z = -X + Y**
18. GATE 2017: When two 8-bit numbers A _ 7 ...A _ 0 and B _ 7 ...B _ 0 in 2’s complement representation (with A _ 0 and B _ 0 as the least significant bits) are added using a ripple-ca… **Key: (A _ 7 . B _ 7 . S _ 7 ' + A _ 7 ' . B _ 7 ' . S _ 7 ) is 1**

## Fixed and floating point

19. GATE 2018: Consider the unsigned 8-bit fixed point binary number representation below, b _ 7 b _ 6 b _ 5 b _ 4 b _ 3 ⋅ b _ 2 b _ 1 b _ 0 where the position of the binary point is be… **Key: Only (iii) and (iv) cannot be exactly represented.**
20. GATE 2017: The n-bit fixed-point representation of an unsigned real number X uses f bits for the fraction part. Let i = n-f. The range of decimal values for X in this representation… **Key: 0 to (2 ^ i - 2 ^ -f )**
21. GATE 2012: The decimal value 0.5 in IEEE single precision floating point representation has ? **Key: fraction bits of 000…000 and exponent value of −1**
22. GATE 2021: Consider the following representation of an number in IEEE 754 single-precision floating point format with a bias of 127. S : 1 E : 10000001 F : 11110000000000000000000 H… **Key: -7.75**
23. GATE 2026: The 32-bit IEEE 754 single precision representation of a number is 0XC2710000. The number in decimal representation is ________ (rounded off to two decimal places). **Key: -60.25**
24. GATE 2017: Given the following binary number in 32-bit (single precision) IEEE-754 format: 00111110011011010000000000000000 The decimal value closest to this floating-point number i… **Key: 2.27 × 10 ^ -1**
25. GATE 2024: The format of a single-precision floating-point number as per the IEEE 754 standard is: Sign (1 bit) Exponent (8 bits) Mantissa (23 bits) Choose the largest floating-poin… **Key: Sign - 0 Exponent - 111 11110 Mantissa - 23 1’s**
26. GATE 2022: Consider three floating point numbers A, B and C stored in registers RA ​, RB ​ and RC respectively as per IEEE-754 single precision floating point format. The 32-bit con… **Key: C = A + B**
27. GATE 2023: Consider the IEEE-754 single precision floating point numbers P=0xC1800000 and Q=0x3F5C2EF4. Which one of the following corresponds to the product of these numbers (i.e.,… **Key: 0xC15C2EF4**
28. GATE 2026: Consider the real valued variables X, Y and Z represented using the IEEE -754 single precision floating-point format. The binary representations of X and Y in hexadecimal… **Key: 35E80000**

## Boolean algebra and gates

29. GATE 2024: For a Boolean variable x , which of the following statements is/are FALSE? **Key: X + 1 =X / X . X=0**
30. GATE 2026: Which one of the following options is not a property of Boolean Algebra? **Key: a · a' = 1**
31. GATE 2012: The truth table represents the Boolean function **Key: X**
32. GATE 2019: Which one of the following is NOT a valid identity? **Key: (x + y) ⊕ z = x ⊕ (y + z)**
33. GATE 2025: Which of the following Boolean algebraic equation(s) is/are CORRECT? **Key: AB + A'C +BC = AB + A'C / (A +C)(A' +B) = AB + A'C / {(A + B' + D')(C +D)(A' +C +D)(A +B +D')}' = A'D + C'D'**
34. GATE 2017: If w, x, y, z are Boolean variables, then which one of the following is INCORRECT? **Key: (wx'(y + xz') + w'x')y = xy'**
35. GATE 2013: Which one of the following expressions does NOT represent exclusive NOR of x and y? **Key: x'⊕y'**
36. GATE 2016: Consider the Boolean operator # with the following properties: x#0 = x, x#1 = x', x#x = 0 and x#x' = 1 Then x#y is equivalent to **Key: x'y + xy'**
37. GATE 2016: Let, x _ 1 ⊕x _ 2 ⊕x _ 3 ⊕x _ 4 = 0 where x _ 1 , x _ 2 , x _ 3 , x _ 4 are Boolean variables, and ⊕ is the XOR operator. Which one of the following must always be TRUE ? **Key: x _ 1 '⊕x _ 3 '= x _ 2 '⊕ x _ 4 '**
38. GATE 2014: Let ⊕ denote the Exclusive OR (XOR) operation. Let ‘1’ and ‘0’ denote the binary constants. Consider the following Boolean expression for F over two variables P and Q: F(… **Key: (P⨁Q)'**
39. GATE 2026: \text{Consider the Boolean expression } F(P, Q) = (\bar{P} + Q) \oplus (\bar{P}Q)\text{. Which of the following expressions is equivalent to } \mathbf{F}\text{?} **Key: [Tex]\overline{P \oplus Q}[/Tex] / [Tex]\bar{P} \oplus Q[/Tex]**
40. GATE 2014: The dual of a Boolean function F(x _ 1 , x _ 2 , ..., x _ n , +, ⋅, '), written as F ^ D , is the same expression as that of F with + and ⋅ swapped. F is said to be self-… **Key: [Tex]2^{2^{(n-1)}}[/Tex]**
41. GATE 2025 (picture): Consider the following logic circuit diagram. Circuit Which is/are the CORRECT option(s) for the output function F ? **Key: (XY)' / X' + Y' + XY' / (XY)' + X' + XY'**
42. GATE 2014: Consider the following Boolean expression for F: F(P, Q, R, S) = PQ + P'QR + P'QR'S The minimal sum-of-products form of F is: **Key: PQ + QR + QS**
43. GATE 2011: The simplified SOP (Sum Of Product) form of the boolean expression (P + Q' + R') . (P + Q' + R) . (P + Q + R') is ? **Key: (P + Q'.R')**
44. GATE 2021: Consider the following Boolean expression. F = (X +Y+Z)(X’ +Y)(Y’ +Z) Which of the following Boolean expressions is/are equivalent to F’ (complement of F)? **Key: XY’ +Z’ / (X + Z’)(Y’ + Z’) / XY’+YZ’ + X’Y’Z’**
45. GATE 2025: Let X be a 3-variable Boolean function that produces output as '1' when at least two of the input variables are '1'. Which of the following statement(s) is/are CORRECT, w… **Key: X ( a , b , X ( a , b , c ))= X ( a , b , c ) / X ( a , b , c )= X ( a , X ( a , b , c ), X ( a , c , c ))**
46. GATE 2010 (picture): What is the Boolean expression for the output f of the combinational logic circuit of NOR gates given below? **Key: (Q+R)'**
47. GATE 2011 (picture): Which one of the following circuits is NOT equivalent to a 2-input XNOR (exclusive NOR) gate? **Key: (figure) .**
48. GATE 2024 (picture): Consider the circuit shown below where the gates may have propagation delays. Assume that all signal transitions occur instantaneously and that wires have no delays. circ… **Key: With no propagation delays, the output Y is always logic Zer / With propagation delays, the output Y can have a transient l**

## K-maps and minimizing

49. GATE 2024: Consider a Boolean expression given by F(X,Y,Z) = Σ(3,5,6,7) Which of the following statements is/are CORRECT? **Key: F ( X , Y , Z )= Π (0,1,2,4) / F ( X , Y , Z )= XY + YZ + XZ**
50. GATE 2015: The total number of prime implicants of the function f(w,x,y,z) = Σ(0, 2, 4, 5, 6, 10) is ______. **Key: 3**
51. GATE 2018: Consider the minterm list form of a Boolean function F given below. F(P, Q, R, S) = Σm(0, 2, 5, 7, 9, 11) + d(3, 8, 10, 12, 14) Here, m denotes a minterm and d denotes a … **Key: 3**
52. GATE 2021: Consider a Boolean function f(w, x, y, z) such that f(w, 0, 0, z) = 1 f(1, x, 1, z) = x + z f(w, 1, y, z) = wz + y The number of literals in the minimum sum-of-products e… **Key: 6**
53. GATE 2015: The number of min-terms after minimizing the following Boolean expression is ______ [D′ + AB′ + A′C + AC′D + A′C′D]′ **Key: 1**
54. GATE 2025: Consider the following four-variable Boolean function in sum-of-product form F(b _ 3 ,b _ 2 ,b _ 1 ,b _ 0 ) = ∑(0,2,4,8,10,11,12) Where the value of the function is compu… **Key: b _ 1 'b _ 0 ' + b _ 2 'b _ 0 ' + b _ 1 b _ 2 'b _ 3**
55. GATE 2025 (picture): Given the following Karnaugh Map for a Boolean function F(w,x,y,z) : K-map Which one or more of the following Boolean expression(s) represent(s) F ? **Key: W'X'Y'Z' + WX'Y'Z' + W'X'YZ' + WX'YZ' + XZ / X'Z' +XZ**
56. GATE 2017: Given f(w,x,y,z) = Σ _ m (0,1,2,3,7,8,10) + Σ _ d (5,6,11,15), where d represents the don’t-care condition in Karnaugh maps. Which of the following is a minimum product-o… **Key: f = (w' + z' )( x' + z )**
57. GATE 2012 (picture): What is the minimal form of the Karnaugh map shown below? Assume that X denotes a don't care term ? **Key: b'd' + b'c'**
58. GATE 2014: Consider the following minterm expression for F : F(P, Q, R, S) = ∑(0, 2, 5, 7, 8, 10, 13, 15) The minterms 2, 7, 8 and 13 are ‘do not care’ terms. The minimal sum-of-pro… **Key: Q'S' + QS**
59. GATE 2026: \begin{aligned} & \text{Consider the following 4-variable Boolean} \\ & \text{function} \\ & F(A, B, C, D) = \Sigma m(0, 1, 2, 3, 8, 9, 10, 11) \\ \\ & \text{Consider A a… **Key: B'**
60. GATE 2026: Consider a Boolean function $F$ with the following min-term expression: F(P, Q, R, S) = sum m(1, 2, 3, 4, 5, 7, 10, 12, 13, 14) Which of the following options is/are the … **Key: [Tex]\bar{P}S + Q\bar{R} + \bar{P}\bar{Q}R + PR\bar{S}[/Tex] / [Tex]\bar{P}S + Q\bar{R} + PQ\bar{S} + \bar{Q}R\bar{S}[/Tex]**
61. GATE 2017 (picture): Consider the Karnaugh map given below, where X represents “ don’t care” and blank represents 0. . Assume for all inputs (a, c, d) the respective complements (a', b', c', … **Key: 1**
62. GATE 2019: What is the minimum number of 2-input NOR gates required to implement a 4 -variable function expressed in sum-of-minterms form as f=Σ(0,2,5,7,8,10,13, 15)? Assume that al… **Key: 3**
63. GATE 2019 (picture): Consider three 4-variable functions f1,f2, and f3, which are expressed in sum-of-minterms as f1=Σ(0,2,5,8,14), f2=Σ(2,3,6,8,14,15), f3=Σ(2,7,11,14) For the following circ… **Key: Σ(7,8,11)**
64. GATE 2024 (picture): Consider 4-variable functions f1, f2, f3, f4 expressed in sum-of-minterms form as given below. f1 = ∑(0,2,3,5,7,8,11,13) f2 = ∑(1,3,5,7,11,13, 15) f3 = ∑(0,1,4,11) f4 = ∑… **Key: Y = ∑(0,1,2,3,4,5,6,7) / Y = Π (8,9,10,11,12,13,14,15)**

## Combinational circuits

65. GATE 2014: Consider the following combinational function block involving four Boolean variables x, y, a, b where x, a, b are inputs and y is the output. C++ f ( x , y , a , b ) { if… **Key: Multiplexer**
66. GATE 2013 (picture): In the following truth table, V = 1 if and only if the input is valid. What function does the truth table represent? **Key: Priority encoder**
67. GATE 2020: A multiplexer is placed between a group of 32 registers and an accumulator to regulate data movement such that at any given point in time the content of only one register… **Key: 5**
68. GATE 2010 (picture): The Boolean expression for the output 'f' of the multiplexer shown below is ? **Key: P ⊕ Q ⊕ R**
69. GATE 2016 (picture): Consider the two cascaded 2-to-1 multiplexers as shown in the ﬁgure. Multiplexers The minimal sum of products form of the output X is **Key: Q'R' + PQR**
70. GATE 2024 (picture): Consider a digital logic circuit consisting of three 2-to-1 multiplexers M1, M2, and M3 as shown below. X1 and X2 are inputs of M1, X3 and X4 are inputs of M2 , A, B and … **Key: 4**
71. GATE 2023 (picture): A Boolean digital circuit is composed using two 4-input multiplexers (M1 and M2) and one 2-input multiplexer (M3) as shown in the figure. X0-X7 are the inputs of the mult… **Key: (1, 1, 0, 1, 1, 1, 0, 0)**
72. GATE 2026 (picture): Consider the digital circuit shown below with two input lines A and B, two select lines S0 and S1, and an output line Y. The blocks Q and M represent an active-high 2:4 d… **Key: 6**
73. GATE 2020 (picture): Consider the Boolean function z(a,b,c). Which one of the following minterm lists represents the circuit given above? **Key: Z = Σ(1,4,5,6,7)**
74. GATE 2021 (picture): Which one of the following circuits implements the Boolean function given below? f(x, y, z) = m _ 0 + m _ 1 + m _ 3 + m _ 4 + m _ 5 + m _ 6 , where m _ i is the i ^ th mi… **Key: (figure)**
75. GATE 2020: If there are m input lines and n output lines for a decoder that is used to uniquely address a byte addressable 1 KB RAM, then the minimum value of m + n i s ____. **Key: 1034**
76. GATE 2012: The amount of ROM needed to implement a 4 bit multiplier is ? **Key: 2 Kbits**
77. GATE 2015: A half adder is implemented with XOR and AND gates. A full adder is implemented with two half adders and one OR gate. The propagation delay of an XOR gate is twice that o… **Key: 12**
78. GATE 2016: Consider an eight-bit ripple-carry adder for computing the sum of A and B, where A and B are integers represented in 2’s complement form. If the decimal value of A is one… **Key: -1**
79. GATE 2025: The following two signed 2's complement numbers (multiplicand M and multiplier Q are being multiplied using Booth's algorithm: M: 1100110111101101 and Q: 1010010010101010… **Key: 13**
80. GATE 2022 (picture): Consider a digital display system (DDS) shown in the figure that displays the contents of register X. A 16- bit code word is used to load a word in X, either from S or fr… **Key: P is 10:2 ^ 10 decoder; Q is 5: 2 ^ 5 decoder; T is 2: 1 mul**

## Flip-flops and counters

81. GATE 2023 (picture): The output of a 2-input multiplexer is connected back to one of its inputs as shown in the figure. Multiplexer Match the functional equivalence of this circuit to one of … **Key: D Latch**
82. GATE 2017 (picture): Consider a combination of T and D flip-flops connected as shown below. The output of the D flip-flop is connected to the input of the T flip-flop and the output of the T … **Key: Q _ 1 Q _ 0 after 3 ^ rd cycle are 11 and after the 4 ^ th c** (sample, gq001)
83. GATE 2015: A positive edge-triggered D flip-flop is connected to a positive edge-triggered JK flipflop as follows. The Q output of the D flip-flop is connected to both the J and K i… **Key: 0110110..**
84. GATE 2025: In a 4-bit ripple counter, if the period of the waveform at the last flip-flop is 64 microseconds, then the frequency of the ripple counter in kHz is ________. (Answer in… **Key: 250**
85. GATE 2011: The minimum number of D flip-flops needed to design a mod-258 counter is **Key: 9**
86. GATE 2010 (picture): In the sequential circuit shown below, if the initial value of the output Q _ 1 Q _ 0 is 00, what are the next four values of Q _ 1 Q _ 0 ? **Key: 11, 10, 01, 00**
87. GATE 2011 (picture): Consider the following circuit involving three D-type flip-flops used in a certain type of counter configuration If at some instance prior to the occurrence of the clock … **Key: 011**
88. GATE 2011 (picture): Consider the following circuit involving three D-type flip-flops used in a certain type of counter configuration. 3 D flip flops If all the flip-flops were reset to O at … **Key: 4**
89. GATE 2015: Consider a 4-bit Johnson counter with an initial value of 0000. The counting sequence of this counter is **Key: 0, 8, 12, 14, 15, 7, 3, 1, 0**
90. GATE 2014: Let k = 2 ^ n . A circuit is built by giving the output of an n-bit binary counter as input to an n-to-2 ^ n bit decoder. This circuit is equivalent to a **Key: k-bit ring counter.**
91. GATE 2021 (picture): Consider a 3-bit counter, designed using T flip-flops, as shown below : 3 bit counter Assuming the initial state of the counter given by PQR as 000, what are the next thr… **Key: 011, 101, 000**
92. GATE 2014 (picture): Sequential Circuit The above synchronous sequential circuit built using JK flip-flops is initialized with Q2Q1Q0=000. The state sequence for this circuit for the next 3 c… **Key: 100, 110, 111**
93. GATE 2025 (picture): Consider the given sequential circuit designed using D-Flip-flops. The circuit is initialized with some value (initial state). The number of distinct states the circuit w… **Key: 8**
94. GATE 2015: The minimum number of JK flip-flops required to construct a synchronous counter with the count sequence (0, 0, 1, 1, 2, 2, 3, 3, 0, 0,…….) is ___________. **Key: 3**
95. GATE 2016: We want to design a synchronous counter that counts the sequence 0-1-0-2-0-3 and then repeats. The minimum number of J-K ﬂip-ﬂops required to implement this counter is __… **Key: 3--4**
96. GATE 2017 (picture): The next state table of a 2-bit saturating up-counter is given below. State Table The counter is built as a synchronous sequential circuit using T flip-flops. The express… **Key: T _ 1 = Q' _ 1 Q _ 0 , T _ 0 = Q' _ 1 + Q' _ 0**
97. GATE 2026: Consider a 2-bit saturating up/down counter that performs the saturating up count when the input P is 0, and the saturating down count when P is 1. The Next State table o… **Key: [Tex]\begin{aligned} D_1 &= \bar{P}Q_1 + \bar{P}Q_0 + Q_1Q_0**
98. GATE 2023 (picture): Consider a sequential digital circuit consisting of T flip-flops and D flip-flops as shown in the figure. CLKIN is the clock input to the circuit. At the beginning, Q1, Q… **Key: (0, 0, 1)**
99. GATE 2018 (picture): Consider the sequential circuit shown in the figure, where both flip-flops used are positive edge-triggered D flip-flops. Flip Flops The number of states in the state tra… **Key: 2**

## Official GATE ECE 2026 paper (from gate2027.iitm.ac.in; figures and keys: ec2026.pdf, eck2026.pdf)
Make these right after the matching topic of the list above; read the figure in the PDF, never draw it from memory.
- Q.20: logic function of a circuit with the inputs A and B (figure)
- Q.27: flip-flops of a ripple counter that counts from 0 to 64 (more than one answer)
- Q.35: negative edge triggered JK flip-flop, J = K = 1, 10 cycles a second (figure)
- Q.48: f(x,y,z) built with a 4:1 multiplexer (figure)
- Q.49: shift-left register and a D flip-flop on one clock, content after the 5th edge (figure)
- Q.56: four-variable Boolean function

## Written so far
gq001 = no. 82; gq002–gq007 = no. 1, 2, 4, 3, 5, 6; gq008 = 8; gq009 = 9; gq010 = 10; gq011 = 7; gq012 = 11; gq013 = 12; gq014 = 13; gq015 = 14; gq016 = 15; gq017 = 16; gq018 = 17. gq019 = 18 … gq034 = 33 (number + 1); gq035 = 35; gq036 = 36; gq037 = 34; gq038 = 37; gq039 = 38; gq040 = 39. gq041 = 40 … gq065 = 64 (number + 1). gq066 = 65 … (see the title of each file). gq100–gq105 = official ECE 2026 paper: Q.20, Q.27, Q.35, Q.48, Q.49, Q.56. The playlist is COMPLETE with 105 questions.
Shorts of the questions: shorts/gate_a.py (1–18), gate_b.py (19–29), gate_c.py (30–40), gate_d.py (41–56), gate_e.py (57–65), gate_f.py (66–85), gate_g.py (86–105); one a day at 16:00 IST, the day after the video.
