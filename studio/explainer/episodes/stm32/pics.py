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
