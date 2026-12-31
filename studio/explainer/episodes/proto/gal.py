from lesson import *
L = Lesson(__file__, "gal", "models", {})
G = [F("net", nd=[["Pi", "dec", "boss", "", 2], ["temp", "bin", "0x76"], ["clock", "oct", "0x68"], ["screen", "hex", "0x3C"]], wr=[["SCL", "oct"], ["SDA", "dec"]], msg=[[0, -1, "red", "+0.1"]], term="120 Ω"), F("twp", noise=1), F("train", y=1.6, fl=[["start", 1, "red"], ["ID", 11, "dec"], ["ctrl", 6, "hex"], ["data", 64, "bin"], ["CRC", 16, "oct"], ["ACK", 2, "white"], ["end", 7, "red"]]), F("shift", lsb=1, u=3.5, clk=1), F("shift", ring=1, u=4.4, clk=1, lb=["boss", "chip", "MOSI", "MISO"]),
 F("plug", kd="db9", hi="2,3,5"), F("plug", kd="rj45", hi="1,2,3,6"), F("plug", kd="usbc"), F("plug", kd="usba"), F("plug", kd="obd", hi="6,14"), F("xcvr", v=1), F("xcvr", v=0), F("wheel", seg=[["static", 60, "bin"], ["dynamic", 25, "dec"], ["symbol", 5, "hex"], ["idle", 10, "white"]], u=0.3, t="5 ms"), F("carx", ry=0.5, rx=0.25, hp="engine"), F("echo", u=1.5), F("echo", u=0.6, term="120 Ω"), F("dif", nz=1), F("samp", u=10), F("eye", op=0.9, box=1), F("eye", op=0.2, box=1)]
for i, g in enumerate(G): L.scene(f"g{i}", "", S(g), "Look at this model now, and look at it for a little while longer.")
L.save()
