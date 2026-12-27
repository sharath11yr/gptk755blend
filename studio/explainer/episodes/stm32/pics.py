# models for the rows of every table, and special cases (read by show.py)
TAB.update({
 "n0.ohmx": "resistor heater heater lamp", "n0.units": "clockgen resistor lamp watch bucket", "n0.power": "lamp fancase heater battery battery",
 "n0.binx": "switches:00000101 switches:00001101 switches:01100100 switches:11001000 switches:01000001", "n0.hexx": "switches:00001010 switches:00011111 switches:00111100 switches:11111111 switches:100000000",
 "n1.names2": "chip:F103 bigchip:F407 chip:F030", "n2.speeds": "clockgen clockgen clockgen chip:HSI",
 "n3.ends": "shelf board shelf", "n3.wear": "calendar:day watch glass", "n3.fits": "code screen thermo speaker camera", "n4.resistor": "lamp lamp warn",
 "n5.tcalc": "watch counter knob fancase", "n5.pwmx": "bulb fancase fancase", "n5.adcx": "thermo heater battery", "n5.sleep": "person cook bed glass",
 "n6.uartx": "train train train", "n6.which": "satellite screen thermo car keyboard",
 "n7.fancalc": "thermo thermo heater fancase", "n7.parkmem": "speaker watch scale speaker", "n7.log": "board shelf chip:8_MB safe",
 "n8.choose": "plug electron oven bag", "n8.rcx": "knob thermo person speaker", "n8.width": "cable electron heater warn", "n8.rise": "no no ok",
 "n9.temp": "thermo heater battery battery", "n9.wd": "guard counter guard", "n9.map": "shelf parcel board shelf board", "n9.hal": "book car parcel wrench", "n9.big": "speaker calc camera ethernet screen bigchip:2_cores",
 "n10.addrm": "shelf board watch lamp clockgen guard", "n10.exc": "plug warn bug finger bell watch houses", "n10.clkn": "chip:HSI clockgen glass watch gears chip:SYSCLK", "n10.sampx": "scope scope scope scope", "n10.roads": "speaker speaker camera screen ethernet screen",
 "n11.fd": "parcel scale car train factory", "n11.which": "thermo screen satellite factory brake keyboard", "n11.swo": "cable cable letter finger magnifier",
 "n12.where": "shelf phonebook board fancase drawers laptop",
 "n13.mist": "lamp cable letter bell cable", "n13.vs": "clockgen board antenna finger bluepill", "n13.fam": "bulb bluepill calc battery antenna bigchip:H7"})

CITY = {"^APB|^AHB": "road", "": "hall"}
SKIN.update({"n1.city": CITY, "n1.trip": {"": "hall"}, "n2.tree": {"^PLL": "hall", "MHz": "hall"}, "n10.map1": CITY, "n10.map2": CITY, "n10.map3": CITY, "n12.big1": {"": "hall"},
 "n10.regs": {"": "drawer"}, "n8.pcb": {"^(top|ground|3.3 V|bottom)": "layer"}, "n0.recap": {}, "n9.exti": {"^[ABC]0": "hall"}, "n9.many": {"": "hall"}})
SCENE.update({"n5.timer": {"^counter": "-"}})
SCENE.update({"n7.locktrip": {"servo / open": "key", "servo / closed": "safe", "^pins": "electron"}, "n7.parktrip": {"^pin A1": "bell", "^pin B6 up": "watch", "^pin B6 down": "watch"}, "n7.fantrip": {"^pin A0": "electron", "^pin A8": "electron"}})
SCENE.update({"n0.loop": {"^330": "-"}})
SCENE.update({"n1.pipe": {"": "-"}, "n13.quiz": {"^72 MHz": "counter", "^ADC": "scope", "^int count": "board", "^UART": "laptop", "": "-"}, "n13.shop": {"^potent": "knob", "^LEDs": "leds"}})
EXTRA["n1.pipe"] = [Mo("+0.0", 6.85, 3.0, 0.68, "belt", still=1)]
# models beside scenes that show only numbers
A = "+0.0"
EXTRA.update({
 "n3.poweroff": [Mo(A, -0.75, -0.3, 0.42, "shelf"), Mo(A, 0.75, -0.3, 0.42, "board", v=1)],
 "n3.stack": [Mo(A, 6.7, 1.2, 0.85, "stack")],
 "n3.why2": [Mo(A, 6.7, 1.3, 0.55, "bucket"), Mo(A, 7.1, 3.6, 0.45, "camera")],
 "n6.cana": [Mo(A, 5.6, 3.9, 0.42, "brake"), Mo(A, 5.6, 2.65, 0.42, "engine"), Mo(A, 5.6, 1.4, 0.42, "speaker")],
 "n6.i2cx": [Mo(A, 7.35, 3.6, 0.42, "screen"), Mo(A, 7.35, 1.95, 0.36, "ball", c="hex"), Mo(A, 7.35, 0.3, 0.42, "chip", t="50")],
 "n0.bin": [Mo(A, -5.6, 1.0, 0.7, "bulb"), Mo(A, 5.6, 1.0, 0.7, "counter", c="bin")],
 "n0.neg": [Mo(A, -6.0, 2.3, 0.8, "counter"), Mo(A, 6.0, 2.2, 0.75, "thermo", c="oct")],
 "n4.line": [Mo(A, 6.7, 2.9, 0.75, "code"), Mo(A, 6.7, 0.7, 0.75, "gears", c="dec")],
 "n10.endian": [Mo(A, 6.7, 2.4, 0.8, "train", c="bin")],
 "n10.eep": [Mo(A, 6.9, 0.3, 0.55, "chip", t="EEPROM"), Mo(A, -6.6, -0.3, 0.55, "pen")],
 "n10.over": [Mo(A, -6.3, 0.4, 0.6, "calc"), Mo(A, 6.6, 0.3, 0.6, "scale")],
 "n9.bitb": [Mo(A, -6.3, 0.9, 0.75, "house", c="bin", t="bit 13"), Mo(A, 6.3, 0.9, 0.75, "houses")],
 "n11.par": [Mo(A, -6.4, 1.0, 0.7, "letter"), Mo(A, 6.4, 1.0, 0.7, "magnifier")],
 "n11.stretch": [Mo(A, -6.6, -1.0, 0.42, "thermo"), Mo(A, 6.8, -0.9, 0.45, "glass")],
})
SCENE["n8.way"] = {"^board": "bigchip:PCB"}
