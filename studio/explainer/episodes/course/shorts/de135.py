from tallkit import *
S = Shorts(__file__, "de135_memory_devices"); T = ("memory hierarchy", "cache", "ram",)
S.add("year", "Your processor waits for a whole year", "1 tick = 1 second. RAM = ?", "5 minutes", "1.2", "If One Tick Were a Second, Your Disk Would Need a Year #shorts", "Why a computer has a whole family of memories.",
 [pic("135", "hook", {"0.1": "0.1", "0.2": "1.1", "0.3": "1.2", "0.4": "2.1", "0.5": "2.2"}), dict(k="txt", y=-1.75, h=0.66, v=[["a register: 1 second", "0.1", "bin"], ["the cache: 3 seconds", "1.1", "bin"], ["the RAM: 5 minutes!", "1.2", "dec"], ["your phone's flash: 4 days", "2.1", "red"], ["a hard disk: 1 year!", "2.2", "red"], ["fast = expensive = small", "3.1", "oct"], ["so: a whole family", "3.2", "bin"]])],
 "A processor makes three billion ticks in one second. Let's slow it down: one tick is now one whole second. |A number in a register is there after one second.",
 "|In the cache: three seconds. |In the RAM: five minutes. The processor could make a tea!",
 "|In the flash memory of your phone: four days. |And on an old hard disk, the processor waits for one whole year!",
 "So why isn't everything a register? |Because fast memory is expensive, and needs much space. |So a computer keeps a little bit very close, and the big rest far away.", tags=("computer architecture", "ssd vs hdd", *T), acc="dec")
S.save()
