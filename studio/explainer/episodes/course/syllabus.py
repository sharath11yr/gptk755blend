"""Digital Electronics playlist: one topic = one video. Every topic page of TutorialsPoint (t:) and GeeksforGeeks (g:) must belong to a
lesson; `python3 syllabus.py tp.html gfg.html` fails if any page is not covered. Writes SYLLABUS.md."""
import re, sys, html, pathlib
U = [
("Digital basics", [
 ("Number Systems", "t:digital-electronics-number-systems t:binary-numbers-representation g:decimal-number-system g:number-system-and-base-conversions g:binary-representations-in-digital-logic", "de01_number_systems"),
 ("Binary to Decimal", "t:binary-to-decimal-conversion t:digital-electronics-base-conversions", "de02_binary_to_decimal"),
 ("Decimal to Binary", "t:decimal-to-binary-conversion", "de03_decimal_to_binary"),
 ("Binary and Octal", "t:binary-to-octal-conversion t:octal-to-binary-conversion", "de04_binary_and_octal"),
 ("Octal and Decimal", "t:octal-to-decimal-conversion t:decimal-to-octal-conversion", "de05_octal_and_decimal"),
 ("Binary and Hexadecimal", "t:binary-to-hexadecimal-conversion t:hexadecimal-to-binary-conversion", "de06_binary_and_hexadecimal"),
 ("Hexadecimal and Decimal", "t:hexadecimal-to-decimal-conversion t:decimal-to-hexadecimal-conversion", "de07_hexadecimal_and_decimal"),
 ("Octal and Hexadecimal", "t:octal-to-hexadecimal-conversion t:hexadecimal-to-octal-conversion", "de08_octal_and_hexadecimal"),
 ("Analog vs Digital: Types of Signals and Systems", "t:types-of-digital-systems t:types-of-signals t:index g:what-is-digital-logic", "de09_analog_and_digital"),
 ("Logic Levels and Pulse Waveforms", "t:logic-levels-and-pulse-waveforms"),
 ("Digital System Components and Operations", "t:digital-system-components t:digital-logic-operations"),
 ("Advantages and Limits of Digital Systems", "t:advantages-and-limitations-of-digital-systems g:characteristics-and-benefits-of-digital-system")]),
("Arithmetic", [
 ("Binary Addition and Subtraction", "t:digital-electronics-binary-arithmetic"), ("Binary Multiplication and Division", "t:digital-electronics-binary-arithmetic"),
 ("Octal Arithmetic", "t:digital-electronics-octal-arithmetic"), ("Hexadecimal Arithmetic", "t:digital-electronics-hexadecimal-arithmetic"),
 ("1's and 2's Complement", "t:digital-electronics-complement-arithmetic"), ("9's, 10's and (r-1)'s, r's Complement", "t:digital-electronics-complement-arithmetic"),
 ("Signed Numbers", "t:signed-binary-arithmetic g:basics-of-signed-binary-numbers-of-ranges-of-different-datatypes"), ("Signed Arithmetic and Overflow", "t:signed-binary-arithmetic"),
 ("Floating Point (IEEE 754)", "g:introduction-of-floating-point-representation")]),
("Codes", [
 ("Binary Codes: the Big Picture", "t:digital-electronics-binary-codes"), ("BCD 8421", "t:what-is-8421-bcd-code"), ("Excess-3 Code", "t:what-is-excess-3-code g:excess-3-code"), ("Gray Code", "t:what-is-gray-code g:what-is-gray-code"),
 ("ASCII Code", "t:digital-electronics-ascii-codes"), ("EBCDIC Code", "t:what-is-ebcdic-code"), ("Code Conversion by Hand", "t:digital-electronics-codes-conversion"),
 ("Parity and Error Detection", "t:error-detection-and-correction-codes g:error-detection-codes-parity-bit-method"), ("Hamming Code: Error Correction", "t:error-detection-and-correction-codes"), ("Block Coding", "g:block-coding-in-digital-electronics")]),
("Logic gates", [
 ("Logic Gates: the Big Picture", "t:logic-gates g:logic-gates"), ("AND Gate", "t:and-gate g:and-gate"), ("OR Gate", "t:or-gate g:or-gate t:difference-between-and-gate-and-or-gate"), ("NOT Gate", "t:not-gate g:not-gate"),
 ("NAND Gate", "g:what-is-nand-gate t:universal-gates-nand-and-nor"), ("NOR Gate", "g:nor-gate t:difference-between-nand-gate-and-nor-gate"), ("XOR Gate", "t:xor-gate g:xor-gate"), ("XNOR Gate", "t:xnor-gate g:xnor-gate"),
 ("NAND as a Universal Gate: NOT, AND, OR, NOR", "t:implementation-of-not-gate-using-nand-gate t:implementation-of-or-gate-from-nand-gate t:implementation-of-and-gate-from-nand-gate t:implementation-of-nor-gate-from-nand-gate g:realization-of-logic-gate-using-universal-gates g:basic-conversion-of-logic-gates"),
 ("XOR and XNOR from NAND", "t:implementation-of-xor-gate-from-nand-gate t:implementation-of-xnor-gate-from-nand-gate"),
 ("NOR as a Universal Gate: NOT, OR, AND, NAND", "t:implementation-of-not-gate-from-nor-gate t:implementation-of-or-gate-from-nor-gate t:implementation-of-and-gate-from-nor-gate"),
 ("XOR and XNOR from NOR", "t:implementation-of-xor-gate-from-nor-gate t:implementation-of-xnor-gate-from-nor-gate"),
 ("Gates from Diodes and Resistors", "t:or-gate-using-diode-resistor-logic"), ("CMOS Inverter and Logic", "t:cmos-logic-gate"), ("CMOS NAND and NOR", "t:implementation-of-nand-nor-gate-using-cmos"), ("Threshold Logic", "t:digital-electronics-threshold-logic")]),
("Boolean algebra", [
 ("Boolean Algebra: the Idea", "t:digital-electronics-boolean-algebra g:boolean-algebra"), ("Laws of Boolean Algebra", "t:laws-of-boolean-algebra"), ("De Morgan's Theorem", "t:digital-electronics-demorgans-theorem"), ("Consensus Theorem", "g:consensus-theorem-in-digital-logic"),
 ("Boolean Functions and Truth Tables", "t:digital-electronics-boolean-functions"), ("Simplifying with Boolean Algebra", "t:simplification-using-boolean-algebra"), ("Functional Completeness", "g:functional-completeness-in-digital-logic"),
 ("Minterms and Maxterms", "t:minterms-and-maxterms-in-boolean-algebra t:maxterms-representation-of-boolean-expression"), ("SOP Form", "g:what-is-sum-of-product-sop-form t:logical-expression-in-sop-and-pos-form"), ("POS Form", "g:what-is-product-of-sum-pos-form t:logical-expression-in-sop-and-pos-form"),
 ("Canonical and Standard Forms", "t:canonical-and-standard-forms g:canonical-and-standard-form t:convert-pos-to-standard-pos-form"), ("Two-Level Logic", "t:two-level-logic-realization g:two-level-implementation-of-logic-gates")]),
("Minimization", [
 ("K-Map: the Idea and 2 Variables", "t:digital-electronics-k-map-minimization g:introduction-of-k-map-karnaugh-map g:minimization-of-boolean-functions"), ("3-Variable K-Map", "t:three-variable-k-map-in-digital-electronics"), ("4-Variable K-Map", "t:four-variable-k-map-in-digital-electronics"),
 ("Don't Care Conditions", "t:don-t-care-conditions-in-k-maps g:dont-care-x-conditions-in-k-maps"), ("5-Variable K-Map", "t:five-variable-k-map-in-digital-electronics g:5-variable-k-map-in-digital-logic"), ("6-Variable K-Map", "t:six-variable-k-map-in-digital-electronics"),
 ("Quine-McCluskey Method", "t:quine-mccluskey-tabular-method g:quine-mccluskey-method"), ("Variable Entrant Map", "g:variable-entrant-map-vem-in-digital-logic")]),
("Combinational circuits", [
 ("What is a Combinational Circuit?", "t:digital-electronics-combinational-circuits g:what-is-combinational-circuit t:digital-arithmetic-circuits"), ("Half Adder", "t:digital-electronics-half-adder g:half-adder-in-digital-logic t:half-adder-with-nand-gates g:half-adder-half-subtractor-using-nand-nor-gates"),
 ("Full Adder", "t:digital-electronics-full-adder g:full-adder-in-digital-logic t:design-full-adder-using-half-adder t:difference-between-half-adder-and-full-adder t:full-adder-with-nand-gates"),
 ("Half Subtractor", "t:digital-electronics-half-subtractor g:half-subtractor-in-digital-logic t:half-subtractor-using-nand-gates"), ("Full Subtractor", "t:digital-electronics-full-subtractor g:full-subtractor-in-digital-logic t:implementation-of-a-full-subtractor-using-two-half-subtractors t:full-subtractor-using-nand-gate"),
 ("Parallel Adder (Ripple Carry)", "t:digital-electronics-n-bit-parallel-adders"), ("Parallel Subtractor and Adder-Subtractor", "t:parallel-adder-and-parallel-subtractor g:parallel-adder-and-parallel-subtractor t:digital-electronics-binary-adder-subtractor"),
 ("Carry Look-Ahead Adder", "g:carry-look-ahead-adder"), ("Serial Adder", "t:digital-electronics-serial-binary-adder"), ("BCD Adder", "g:bcd-adder-in-digital-logic"),
 ("Multiplexer", "t:digital-electronics-multiplexers g:multiplexers-in-digital-logic"), ("Building Bigger Multiplexers", "t:multiplexer-design-procedure-and-applications"), ("Boolean Functions with a Multiplexer", "t:two-variable-function-using-4-1-multiplexer t:three-variable-function-using-8-1-multiplexer"),
 ("Multiplexer as a Universal Gate", "t:multiplexer-universal-logic-gate t:and-gate-using-2-1-mux t:or-gate-using-2-1-mux t:not-gate-using-2-1-mux"), ("Demultiplexer", "t:digital-electronics-demultiplexers t:difference-between-multiplexer-and-demultiplexer"),
 ("Decoder", "t:digital-electronics-decoders g:binary-decoder-in-digital-logic g:encoders-and-decoders-in-digital-logic"), ("Circuits using a Decoder", "g:combinational-circuits-using-decoder"), ("Encoder", "t:digital-electronics-encoders g:encoder-in-digital-logic"), ("Priority Encoder", "t:digital-electronics-priority-encoders"), ("Keyboard Encoder", "t:digital-electronics-keyboard-encoders"),
 ("7-Segment Display and BCD Decoder", "t:seven-segment-led-display g:bcd-to-7-segment-decoder"), ("Comparator", "t:digital-electronics-comparators g:magnitude-comparator-in-digital-logic"), ("Parity Generator and Checker", "t:parity-bit-generator-and-checker"),
 ("Code Converters: Binary and BCD", "t:digital-electronics-code-converters t:binary-to-decimal-converter t:decimal-to-bcd-converter t:bcd-to-decimal-converter"), ("Binary and Gray Code Converter", "t:binary-to-gray-code-converter t:gray-code-to-binary-converter g:code-converters-binary-to-from-gray-code"),
 ("BCD and Excess-3 Converter", "t:bcd-to-excess-3-converter t:excess-3-to-bcd-converter g:code-converters-bcd8421-to-from-excess-3"), ("Arithmetic Logic Unit (ALU)", "t:arithmetic-logic-unit"), ("Hazards", "g:static-hazards-in-digital-logic")]),
("Sequential circuits", [
 ("What is a Sequential Circuit?", "t:digital-electronics-sequential-circuits g:introduction-of-sequential-circuits g:difference-between-combinational-and-sequential-circuit"), ("One-Bit Memory Cell", "g:one-bit-memory-cell-or-basic-bistable-element"), ("Latches", "t:digital-electronics-latches g:latches-in-digital-logic"),
 ("Clock and Triggering", "t:clock-signal-and-triggering t:flip-flop-triggering-methods t:edge-triggered-flip-flop"), ("Latch vs Flip-Flop: the Big Picture", "t:digital-electronics-flip-flops g:difference-between-flip-flop-and-latch g:flip-flop-types-their-conversion-and-applications"), ("SR Flip-Flop", "t:what-is-sr-flip-flop g:sr-flip-flop t:synchronous-or-clocked-sr-flip-flop t:asynchronous-or-unclocked-sr-flip-flop"),
 ("D Flip-Flop", "t:what-is-d-flip-flop g:d-flip-flop"), ("JK Flip-Flop", "t:what-is-jk-flip-flop g:what-is-jk-flip-flop t:clocked-jk-flip-flop"), ("Race-Around Condition", "t:race-around-condition-in-jk-flip-flop"), ("Master-Slave JK Flip-Flop", "t:master-slave-jk-flip-flop g:master-slave-jk-flip-flop"), ("T Flip-Flop", "t:what-is-t-flip-flop g:t-flip-flop"),
 ("Flip-Flop Conversion: the Method", "t:digital-electronics-conversion-of-flip-flops"), ("Converting SR to D, T and JK", "t:conversion-of-sr-flip-flop-to-jk-flip-flop g:conversion-of-s-r-flip-flop-into-d-flip-flop g:conversion-of-s-r-flip-flop-into-t-flip-flop"), ("Converting JK to D and T", "t:conversion-of-jk-flip-flop-to-t-flip-flop g:conversion-of-j-k-flip-flop-into-t-flip-flop g:conversion-of-j-k-flip-flop-into-d-flip-flop"),
 ("Registers", "t:binary-registers-in-digital-electronics"), ("Shift Registers", "t:digital-electronics-shift-registers g:shift-registers-in-digital-logic"), ("SISO Shift Register", "g:siso-shift-register"), ("SIPO Shift Register", "g:sipo-shift-register"), ("PISO Shift Register", "g:piso-shift-register"), ("PIPO Register", "g:pipo-shift-register"),
 ("Bidirectional Shift Register", "t:bidirectional-shift-register-in-digital-electronics"), ("Universal Shift Register", "g:universal-shift-register-in-digital-logic"), ("Uses of Shift Registers", "t:application-of-shift-registers"),
 ("Counters: the Big Picture", "t:digital-electronics-counters g:counters-in-digital-logic g:registers-vs-counters"), ("Ripple (Asynchronous) Counter", "g:ripple-counter-in-digital-logic t:binary-counter-in-digital-electronics"), ("Synchronous Counter", "t:design-of-synchronous-counter t:difference-between-synchronous-and-asynchronous-counter"),
 ("Mod-N and Decade Counters", "t:non-binary-counter-in-digital-electronics"), ("Ring Counter", "g:ring-counter-in-digital-logic"), ("Johnson Counter", "g:n-bit-johnson-counter-in-digital-logic"), ("Counter for Any Sequence", "g:design-counter-given-sequence"),
 ("Finite State Machines: Mealy and Moore", "t:digital-electronics-finite-state-machines g:synchronous-sequential-circuits-in-digital-logic"), ("Designing a Sequence Detector", "t:digital-electronics-finite-state-machines"), ("State Reduction and Assignment", "g:state-reduction-and-state-assignment"), ("Algorithmic State Machine Charts", "t:algorithmic-state-machine-charts"),
 ("Asynchronous Sequential Circuits", "g:asynchronous-sequential-circuits"), ("Sequential Binary Multiplier", "g:sequential-binary-multiplier")]),
("Converters, memory and hardware", [
 ("Analog to Digital Converter (ADC)", "t:analog-to-digital-converter g:analog-to-digital-conversion"), ("Digital to Analog Converter (DAC)", "t:digital-to-analog-converter g:digital-to-analog-conversion"), ("ADC and DAC Chips", "t:dac-and-adc-ics"),
 ("Memory Devices", "t:memory-devices"), ("RAM and ROM", "t:ram-and-rom g:classification-and-programming-of-read-only-memory-rom"), ("Cache Memory", "t:cache-memory-design"), ("Programmable Logic Devices", "t:programmable-logic-devices"), ("PLA", "t:programmable-logic-array g:programmable-logic-array"), ("PAL", "t:programmable-array-logic g:programming-array-logic"), ("FPGA", "t:field-programmable-gate-arrays g:fpga-full-form"),
 ("Types of Integrated Circuits", "g:types-of-integrated-circuits"), ("Logic Families: TTL, ECL, CMOS", "t:digital-electronics-families g:introduction-to-logic-family"), ("CPU Architecture", "t:cpu-architecture")]),
("HDL and digital communication", [
 ("Hardware Description Language", "g:hardware-description-language"), ("Verilog Data Types", "g:verilog-data-types"), ("Combinational Circuits in Verilog", "g:hdl-model-of-combinational-circuits"), ("Sequential Circuits in Verilog", "g:hdl-model-of-sequential-circuits"),
 ("Line Coding: Unipolar, Polar, Bipolar", "g:difference-between-unipolar-polar-and-bipolar-line-coding-schemes"), ("Scrambling", "g:what-is-scrambling-in-digital-electronics"), ("Baseband and Broadband", "g:difference-between-broadband-and-baseband-transmission"), ("Transmission Impairment", "g:transmission-impairment-in-data-communication"), ("Modulation", "g:analog-to-analog-conversion-modulation"),
 ("GATE and Placement Questions: Full Revision", "t:digital-electronics-quick-guide g:digital-logic-gate-questions g:digital-logic-design-mcqs g:lmn-digital-electronics")])]
SKIP = {"t:digital_marketing_tutorials", "t:digital-electronics-useful-resources", "t:digital-electronics-discussion", "t:digital-electronics-pdf-version", "g:digital-electronics-logic-design-tutorials"}  # not topics
have = {k for _, ls in U for l in ls for k in l[1].split()}
if len(sys.argv) > 2:
    want = {}
    for f, tag, pat in ((sys.argv[1], "t:", r'<a[^>]+href="([^"]*digital[^"]*)"[^>]*>(.*?)</a>'), (sys.argv[2], "g:", r'<a[^>]+href="(https://www.geeksforgeeks.org/digital-logic/[^"]*)"[^>]*>(.*?)</a>')):
        for h, x in re.findall(pat, open(f, errors="ignore").read(), re.S):
            x = html.unescape(re.sub("<[^>]+>", "", x)).strip()
            if x: want.setdefault(tag + re.sub(r"\.html?$", "", h.rstrip("/").split("/")[-1]), x)
    missing = {k: v for k, v in want.items() if k not in have | SKIP}; bad = have - set(want)
    print(len(want), "pages on the two sites;", len(missing), "missing", missing, "; unknown:", bad)
    if missing: sys.exit(1)
n = 0; o = ["# Digital Electronics: full playlist (one topic, one video)", "", "Every topic page of TutorialsPoint and GeeksforGeeks is mapped to a lesson (`syllabus.py` checks it).", ""]
for u, ls in U:
    o += [f"## {u}", ""]
    for l in ls: n += 1; o.append(f"{n}. {l[0]}" + (" (written)" if len(l) > 2 else ""))
    o.append("")
pathlib.Path(__file__).with_name("SYLLABUS.md").write_text("\n".join(o)); print(n, "lessons")
