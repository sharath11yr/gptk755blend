# Playlist "Analog Electronics" – topic list

Rules: RULES.md (all of it, also "What the owner's reference video does well"), plus: **explain cycle by cycle**. The circuit and its scope stand side by side (`rect` and its relatives in `src/course/anakit.tsx`), the source runs, stops at the peak, is explained, and runs on. First half, second half, second cycle as a guess for the viewer, then full speed.
Every calculating lesson: at least three different numbers and one interview or exam question. Conventional current everywhere, electrons once per device.
**Status: base sample an01 APPROVED on 27 December 2026: write the whole playlist, in this order. The queue renders it behind Digital and GATE. Nothing of Analog is uploaded before the owner names the start date. Division is written ÷, never a colon.**
Sources: TutorialsPoint (Basic Electronics, Electronic Circuits, Amplifiers, Sinusoidal Oscillators, Pulse Circuits, Linear Integrated Circuits), GeeksforGeeks analog list, the owner's own list (numericals of BJT, MOSFET, op-amp; bypass and coupling capacitors). ADC and DAC are finished in the Digital playlist.
Compared on 27 December 2026 with the GeeksforGeeks pages ac-tutorial (Analog Circuit Tutorial) and last-minute-notes-analog-circuits: the lessons with b and c come from there. CMOS logic is in the Digital playlist.

## A. The start: voltage, current and the parts
1 voltage and current, inside the wire and the battery (BASE SAMPLE an01) · 2 inside the resistor: what resistance is · 3 Ohm's law with numbers · 4 power and heat · 5 resistors in series, voltage divider · 6 resistors in parallel, current divider · 7 Kirchhoff's two laws · 8 Thevenin and Norton · 9 resistor types, colour code, SMD codes, thermistor, LDR, varistor · 10 AC: cycle, frequency, peak, RMS · 11 inside the capacitor · 12 charging and discharging moment by moment · 13 types of capacitors, polarity, codes · 13b capacitors in series and parallel · 14 inside the inductor, the magnetic field · 15 inductors in series, parallel, mutual inductance, types · 16 the transformer · 17 transformer types, losses, efficiency · 18 reactance and impedance · 19 how to read an oscilloscope
(The numbers after this part move by two; the final numbers come from the order in publish_analog.json.)
## B. Semiconductors and the diode
18 conductor, insulator, semiconductor, energy bands · 19 intrinsic and doped silicon, N and P · 20 drift, diffusion, Hall effect · 21 the PN junction · 22 forward bias · 23 reverse bias, breakdown (avalanche, Zener) · 24 the diode curve, 0.7 V, temperature · 25 diode models and diode numericals · 26 static and dynamic resistance, load line of a diode · 27 capacitance and switching time, diode as a switch · 28 Zener diode · 29 Schottky diode · 30 LED · 31 photodiode, avalanche photodiode and solar cell · 32 varactor, tunnel, PIN, laser diode · 33 how to read a datasheet, test a diode
## C. Rectifiers and power supplies
34 **half-wave rectifier (SAMPLE)** · 35 full wave with centre tap · 36 bridge rectifier · 37 ripple, efficiency, form factor, transformer use: compared · 38 capacitor filter, cycle by cycle · 39 inductor, LC and pi filter · 40 rectifier and filter numericals · 41 Zener regulator · 42 Zener numericals · 43 series and shunt transistor regulator · 44 IC regulators 78xx, 79xx, LM317 · 45 a complete power supply, part by part · 46 voltage doubler, tripler, multiplier · 47 linear against switching · 48 buck · 49 boost · 50 buck-boost · 51 SMPS, the phone charger
## D. Shaping waves
52 RC low-pass · 53 RC high-pass · 54 RC as integrator and differentiator · 55 RL and RLC, resonance, band-pass, band-stop · 56 positive clippers · 57 negative clippers · 58 biased and two-sided clippers · 59 clampers, cycle by cycle · 60 biased clampers · 61 clipper and clamper numericals · 62 filter numericals, decibel, Bode plot
## E. The BJT
63 why we need a transistor · 64 NPN from the inside · 65 PNP · 66 alpha, beta, the three currents · 67 cut-off, active, saturation · 68 input and output curves · 69 transistor as a switch · 70 load line and Q point · 71 why the Q point moves: temperature, thermal runaway, stability · 72 fixed bias · 73 collector feedback bias · 74 emitter bias · 75 voltage divider bias · 76 bias compensation with diode, thermistor · 77 BJT DC numericals
## F. BJT amplifiers
78 how a transistor amplifies, cycle by cycle · 79 coupling capacitors · 80 bypass capacitor · 81 small-signal model: re and T-model · 81b hybrid-pi model · 81c h-parameter model · 82 common emitter · 83 common base · 84 common collector, emitter follower · 85 the three compared · 86 input and output resistance, loading · 87 CE numericals · 88 low-frequency response: which capacitor sets the limit · 88b the capacitances inside the BJT, Miller's theorem · 88c high-frequency response, upper cut-off frequency · 89 Darlington · 90 cascode · 91 current mirror, current repeater · 91b better mirrors: with a third transistor, Widlar, Wilson · 92 differential amplifier
## G. FET and MOSFET
93 JFET · 94 JFET curves and bias · 94b JFET small-signal model and amplifiers · 94c frequency response of the JFET amplifier · 95 MOSFET, enhancement · 96 depletion MOSFET · 97 MOSFET curves and regions · 98 MOSFET as a switch, gate driver · 99 MOSFET bias, MOSFET current mirror · 99b MOSFET small-signal model · 100 common source · 101 source follower, common gate · 102 MOSFET numericals · 103 BJT against MOSFET · 104 IGBT, SCR, TRIAC, DIAC
## H. Many stages and power
105 multistage, gain in dB · 106 RC coupling · 107 transformer coupling · 108 direct coupling · 109 class A · 110 transformer coupled class A · 111 class B push-pull · 112 crossover distortion, class AB · 113 class C · 114 class D · 115 heat sink, efficiency, power numericals · 116 tuned amplifiers (single, double, stagger) · 117 noise in amplifiers
## I. Feedback
118 negative feedback · 119 the four kinds of feedback · 120 what feedback does to gain, bandwidth, resistance · 121 feedback numericals
## J. The op-amp
121b integrated circuits: how a whole circuit gets onto one chip · 122 what is inside an op-amp · 123 ideal and real, open loop · 124 virtual short · 125 inverting · 126 non-inverting, voltage follower · 127 adder, averager · 128 subtractor, instrumentation amplifier · 129 integrator · 130 differentiator · 131 V to I and I to V · 132 log and antilog · 133 comparator, zero crossing · 134 Schmitt trigger · 135 precision rectifier · 136 op-amp clippers and clampers, peak detector, sample and hold · 137 active low-pass and high-pass · 138 band-pass, notch, all-pass · 139 Butterworth, Chebyshev, order · 140 slew rate, offset, bias current, CMRR · 141 op-amp numericals I · 142 op-amp numericals II
## K. Oscillators
143 how a circuit starts to swing, Barkhausen · 144 the LC tank · 145 Hartley · 146 Colpitts · 147 Clapp · 148 RC phase shift · 149 Wien bridge · 150 crystal · 151 negative resistance, tunnel diode oscillator · 152 oscillator numericals
## L. Pulses and timers
153 transistor as a switch: rise, storage, fall time · 154 astable · 155 monostable · 156 bistable · 157 sweep and time base · 158 bootstrap and Miller sweep · 159 UJT and relaxation oscillator · 160 blocking oscillator · 161 synchronization · 162 sampling gates · 163 555 inside · 164 555 astable · 165 555 monostable · 166 555 bistable, PWM, numericals · 167 square, triangle, function generator · 168 phase locked loop
## M. The end
169 AM and FM detector, a complete radio, part by part · 170 how to find a fault in a circuit · 171 interview questions: diodes · 172 interview questions: transistors · 173 interview questions: op-amps

## Order inside every lesson (owner, 27 December 2026, after the half-wave sample: "representation and explanation are very clear")
Go from the base to the advanced level, nothing is taken for granted, also not what Digital already touched.
1. **Where is it connected?** Build the circuit part by part, so that everybody sees the place.
2. **The concept:** what it does there, with something you can see (more voltage: the lamp glows brighter).
3. **Inside:** open the part (wire, battery, resistor, capacitor, diode …) and show how it works in the material.
4. **How do we get exactly this much?** Numbers, at least three.
5. **Where is it really used?** Name the device AND the place in it. Not only "the output looks like this", but who needs this output.
6. Common doubts, one interview question, your turn.
Length: as long as the topic needs, but no repetition (the sample of 13 minutes was "a bit lengthy, but doesn't feel lengthy").
