"""Makes the 'From zero' part of the ESP32 and the Raspberry Pi course out of the checked one of the STM32 course. python3 episodes/make_zero.py"""
import pathlib
D = pathlib.Path(__file__).parent; src = (D / "stm32/s0_from_zero.py").read_text()
def rep(s, *pairs):
    for a, b in pairs:
        assert a in s, a; s = s.replace(a, b)
    return s
SIZE = '''L.scene("size", "Kilobyte, megabyte, gigabyte", Tb("bin", ["name", "how many bytes?", "what fits in?"], ["bin", "white", "dec"], [3.2, 5.0, 6.4], [["1 byte", "8 bits", "one letter"], ["1 KB", "about 1,000", "half a page of text"], ["1 MB", "about 1,000,000", "one minute of music"], ["1 GB", "about 1,000,000,000", "hundreds of photos"]], ["0.1", "0.2", "0.3", "0.4"], ink=1),
  ("How big is a byte? |One letter fits into it. |A thousand bytes are a kilobyte. That's about half a page of text. To be exact, for a chip it's one thousand twenty four, because that's two times two, ten times. |A million bytes, a megabyte. That's about one minute of music. |And a thousand million bytes are a gigabyte. Hundreds of photos. |" + "SIZEEND", "Every step is 1000 times bigger"))
'''
def make(out, id, over, size_end, *pairs):
    s = rep(src, ('"s0"', f'"{id}"'), ('STM32 COMPLETE COURSE', over), *pairs)
    s = s.replace('L.scene("hex", ', SIZE.replace('|" + "SIZEEND', size_end) + 'L.scene("hex", ', 1)
    (D / out).write_text(s)
make("esp32/e0_from_zero.py", "e0", "ESP32 COMPLETE COURSE", "Our small chip has kilobytes of fast memory, and some megabytes for the program.",
  ('O("pill", "+0.0", -3.6, 2.2, s=1.0, on=1, bl=15)', '*board("+0.0", -3.6, 2.4, 0.95)'),
  ('"Before we open the chip, we need only a few ideas.', '"Welcome to Get Your Roots. This is the complete course about the ESP thirty two, for everybody, who has never touched a chip. Before we open it, we need only a few ideas.'),
  ("0x4001100C ???", "0x3FF44008 ???"), ('72 MHz: our clock', '240 MHz: our clock'), ('1 µs: 72 ticks', '1 µs: 240 ticks'), ("seventy two ticks", "two hundred forty ticks"),
  ("An STM thirty two is nothing else.", "An ESP thirty two is nothing else."), ("So what is 0x4001100C?", "So what is 0x3FF44008?"), ('enumerate("4001100C")', 'enumerate("3FF44008")'),
  ('"0100", "0000", "0000", "0001", "0001", "0000", "0000", "1100"', '"0011", "1111", "1111", "0100", "0100", "0000", "0000", "1000"'), ('["…08", ""]', '["…04", ""]'), ('["…0C", ""]', '["…08", ""]'), ('["…10", ""]', '["…0C", ""]'),
  ("the house of the pins of port C", "write here: pins go on"), ("That's why the chip is called STM thirty two.", "That's where the thirty two in the name ESP thirty two comes from."), ("And in this house live the switches of some pins. Write a number into it, and a lamp goes on.", "And this house switches the pins on. Write a number into it, and a lamp goes on."),
  ("A program for an STM thirty two does this all day long.", "A program for a chip does this all day long."), ('("72 MHz", "14 ns: our chip", "oct")', '("240 MHz", "4 ns: our chip", "oct")'), ("seventy two million rounds. Each one takes only fourteen nanoseconds.", "two hundred forty million rounds. Each one takes only about four nanoseconds."),
  ('"Part 1: we open the chip"', '"next: your first program"'), ("More you don't need. Now we open the chip.", "More you don't need. Next, we write a first program."))
make("rpi/r0_from_zero.py", "r0", "RASPBERRY PI COMPLETE COURSE", "A Raspberry Pi has gigabytes of memory, and that's one big difference to a small chip.",
  ('O("pill", "+0.0", -3.6, 2.2, s=1.0, on=1, bl=15)', '*pi("+0.0", -3.7, 2.4, 0.78, names=False)'),
  ('"Before we open the chip, we need only a few ideas.', '"Welcome to Get Your Roots. This is the complete course about the Raspberry Pi, for everybody, who begins at zero. Before we touch it, we need only a few ideas.'),
  ("0x4001100C ???", "0x1F000E2000 ???"), ("Our chip works with three point three.", "The pins of a Raspberry Pi work with three point three."), ('("our chip: 3.3 V", "bin")', '("our pins: 3.3 V", "bin")'),
  ('["M", "mega", "× 1,000,000", "72 MHz: our clock"]', '["G", "giga", "× 1000 million", "2.4 GHz: our clock"], ["M", "mega", "× 1,000,000", "Mbit/s: internet"]'), ('["0.1", "0.2", "0.3", "0.4", "0.5"], ink=2),\n  ("Nobody', '["0.1", "0.2", "0.3", "0.4", "0.5", "0.6"], ink=2),\n  ("Nobody'), ("|Mega means a million.", "|Giga means a thousand million. That's the clock of our processor. |Mega means a million."),
  ('1 µs: 72 ticks', '1 µs: 2400 ticks'), ("In one microsecond, our chip makes seventy two ticks.", "In one microsecond, our processor makes two thousand four hundred ticks."), ("Mega, kilo, milli, micro, nano", "Giga, mega, kilo, milli, micro, nano"),
  ("An STM thirty two is nothing else. Only switches", "The processor of a Raspberry Pi is nothing else. Only switches"),
  ("A program for an STM thirty two does this all day long.", "A processor does this all day long."), ('("72 MHz", "14 ns: our chip", "oct")', '("2.4 GHz", "0.4 ns: our chip", "oct")'), ("And our chip makes seventy two million rounds. Each one takes only fourteen nanoseconds.", "And our processor makes two thousand four hundred million rounds. Each one takes less than half a nanosecond."),
  ("thirty two bits are one word for our chip.", "sixty four bits fit into one drawer of our processor."), ("On it stands for example five hundred", "On it stands for example five hundred"),
  ('"Part 1: we open the chip"', '"next: your first day"'), ("More you don't need. Now we open the chip.", "More you don't need. Next comes your first day with the Raspberry Pi."),
  ("So what is 0x4001100C?", "So what is 0x1F000E2000?"), ('-5.6 + i * 1.6, 3.4, t=ch, w=1.3, c="hex" if i < 4', '-5.85 + i * 1.3, 3.4, t=ch, w=1.1, c="hex" if i < 5'), ('enumerate("4001100C")', 'enumerate("1F000E2000")'), ('-5.6 + i * 1.6, 2.2, b, 0.34', '-5.85 + i * 1.3, 2.2, b, 0.3'),
  ('"0100", "0000", "0000", "0001", "0001", "0000", "0000", "1100"', '"0001", "1111", "0000", "0000", "0000", "1110", "0010", "0000", "0000", "0000"'), ("8 signs × 4 bits = 32 bits", "10 signs × 4 bits = 40 bits"), ('["…08", ""]', '["…1FFC", ""]'), ('["…0C", ""]', '["…2000", ""]'), ('["…10", ""]', '["…2004", ""]'),
  ("the house of the pins of port C", "write here: pins go on"), ("Eight signs. |Every sign is four bits, so together thirty two bits. That's why the chip is called STM thirty two.", "Ten signs. |Every sign is four bits, so together forty bits."), ("In the chip, there are many small houses", "In a computer, there are many small houses"), ("And in this house live the switches of some pins. Write a number into it, and a lamp goes on. That's the whole secret, and you will do it yourself in part four.", "And this house switches the pins on. Write a number into it, and a lamp goes on. That's the whole secret, and we will calculate this number in part six."))
