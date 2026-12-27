import re,pathlib
D=pathlib.Path(".")
def mk(src,dst,sid,rep=(),drop=()):
    s=(D/f"{src}.py").read_text()
    old=re.search(r'Lesson\(__file__, "(\w+)"',s)[1]; s=s.replace(f'Lesson(__file__, "{old}"',f'Lesson(__file__, "{sid}"',1)
    for n in drop:  # a whole scene, up to the next line that begins a new statement
        s,k=re.subn(rf'(?ms)^L\.scene\("{n}",.*?(?=^(?:L\.|#|[A-Za-z]\w* ?=|def |$(?=\n)))',"",s,1); assert k==1,(dst,n)
    for a,b in rep:
        assert s.count(a)>=1,(dst,a[:70]); s=s.replace(a,b)
    s=s.replace("\nL.save()","\nimport show; show.up(L)\nL.save()"); (D/f"{dst}.py").write_text(s)
mk("s7_projects","n7_projects","n7",drop=["bal","balhw","baltrip","balclk","balx","balmem"],rep=[
 ('text="Four Projects"','text="Three Projects"'),
 ("In this part, we build four things. A clever fan, a parking helper, a door lock, and a robot that balances.","In this part, we build three things. A clever fan, a parking helper, and a door lock."),
 ("Four projects, always the same way.","Three projects, always the same way."),(" |The robot: all of it, five hundred times in a second.",""),
 ('-5.6 + i * 3.73, 3.0, 3.4, 1.9, t, c, th=0.55) for i, (t, c) in enumerate([(["fan"','-5.2 + i * 5.2, 3.0, 4.6, 1.9, t, c, th=0.55) for i, (t, c) in enumerate([(["fan"'),
 (', (["robot", "I2C → PWM"], "hex")',''),('Lb("0.5", 0, 0.7, "Which pin?','Lb("0.4", 0, 0.7, "Which pin?'),('Lb("0.6", 0, -1.2, "Part 8: a boss for many jobs"','Lb("0.5", 0, -1.2, "Part 8: your own board"'),
 ("In part eight, the chip gets a boss, who shares the time between many jobs.","In part eight, we leave the loose wires behind, and make our own board."),
 ("balance: every 2 ms","sensor: every 2 ms"),("The balance, every two milliseconds.","The sensor, every two milliseconds."),
 (" For bigger projects there are ready programs, that share the time. One famous name is FreeRTOS. But start with a simple timer."," All you need for this is a simple timer."),
])
# the doubt about the motor goes
p=D/"n7_projects.py"; s=p.read_text(); a=s.index('  ("why does my chip restart, when the motor starts?"'); b=s.index('  ("how can one core do everything'); p.write_text(s[:a]+s[b:])
mk("s11_board","n8_board","n8",drop=["pi","pitrip","piclk"],rep=[('0.6, "motor", "red")','0.6, "heater", "red")'),('0.5, "motor", "red")','0.5, "heater", "red")'),("Power and motors go","Power and heaters go"),('"small motor"','"small heater"'),('"strong motor"','"strong heater"'),("One ampere for a small motor","One ampere for a small heater"),("The motor must stop","The machine must stop"),("A limit for every motor.","A limit for every output."),("title(11,","title(8,"),("Part 12: the secret corners","Part 9: the secret corners")])
mk("s12_more_stm32","n9_corners","n9",rep=[('("motor, 1"','("stop, 1"'),("Now the motor rings with priority one","Now the stop button rings with priority one"),("When the motor is ready","When it is ready"),("Important for sound and for motors!","Important for sound!"),("voltage and current of a motor","voltage and current of a battery"),("Good for a motor!","Good for a heater!"),("= motor.c, line 57","= heater.c, line 57"),("belongs to the file motor,","belongs to the file heater,"),("and one drives the motors","and one looks after the pins"),("title(12,","title(9,"),("Project 9: a black box","Project 4: a black box"),
 ("Do you remember the race, when two tasks changed the same number? With single bits it's the same problem. Read, change, write, and somebody comes in between.","To change one single bit, the core normally needs three steps. Read, change, write. But what if a bell rings just in between, and changes the same number? Then one of the two changes is lost."),
 ("Part 13: now you start yourself","Part 10: the complete map of the chip"),("Only one thing is missing: your own hands. So let's start.","But we have always seen only one room at a time. So in the next part, we draw the complete map.")])
mk("s14_architecture","n10_map","n10",rep=[("Xt(1, ","Xt(10, "),('sub=f"Deeper part {n} of 4"','sub=f"Part {n} of 13"'),
 ("You have your first projects. Now we go one level deeper, for everybody who wants to know everything. |In these last four parts, we build the complete map of the chip, piece by piece, and at the very end, we connect all the pieces in one single picture.","You know many rooms of this chip now. But how do they all hang together? |In this part, we draw the complete map, piece by piece. First the power, then the roads, then every single house."),
 ("with an RTOS: one for each task","for your program, if you want"),("The process stack is for the tasks of an RTOS. So if a task makes a mess on its own stack, the interrupts still have a clean one.","The process stack is only for your program, if you switch it on. So if your program makes a mess on its own stack, the interrupts still have a clean one."),
 ("Remember these three, SVC, PendSV and SysTick. An operating system is built with exactly these three bells, and we will see it soon.","The one you need every day is the SysTick. It's the reason, why the delay function knows, how long a millisecond is."),("SVC, PendSV, SysTick: made for an RTOS","1 to 15: the core. From 16: the helpers"),
 ('"task A", "bin"','"your program", "bin"'),('"task B", "dec"','"the radio", "dec"'),("task A writes to task B?","the radio writes into your part?"),
 ("Now task A tries to write into the area of task B.","Now the radio code has a mistake, and tries to write into the area of your program."),("Every task stays in its garden","Everybody stays in the own garden"),
 ("But in a motor control, the current must be measured in one exact moment.","But in a battery charger, the current must be measured in one exact moment."),("at once measures the motor current","at once measures the charging current"),('"motor current"','"charging current"'),
 ("Now your program can switch off the motors, or land.","Now your program can still land the drone safely."),
 ('("3 bells", "SVC, PendSV, SysTick", "bin")','("15 bells", "of the core itself", "bin")'),("Three bells are made for an operating system.","The first fifteen bells belong to the core itself."),
])
mk("s15_deeper_wires","n11_wires","n11",rep=[("Xt(2, ","Xt(11, "),('sub=f"Deeper part {n} of 4"','sub=f"Part {n} of 13"'),("the CRC from part twelve","the CRC from part nine"),
 ("Next: the whole RTOS","Next: everything connected"),("In the next part, we open the operating system, and look at every single gear.","In the next part, we connect everything. One press of a button, followed through the whole chip."),
 ('"motor stops"','"fan stops"'),("a motor stops, and nobody knows why","a fan stops, and nobody knows why"),("and the motor runs. Repeat","and the fan runs. Repeat")])
mk("s13_start_yourself","n13_start","n13",rep=[('"RTOS, motor, your project"','"your own project"'),("And then come an RTOS, a motor with PID, and your own project. Not a perfect one, but yours.","And then comes your own project. Not a perfect one, but yours."),("lamps, small motors","lamps, small devices")])
for i,n in enumerate("s0_from_zero s1_what_is_stm32 s2_clock s3_memory s4_first_program s5_helpers s6_protocols".split()):
    mk(n,"n"+n[1:],f"n{i}",rep=[("A motor with three quarters of its power","A big fan with three quarters of its power"),("so the motor is silent","so the fan is silent"),("The motor stops.","The machine stops."),("motor, 3 quarters","big fan, 3 quarters"),("STOP motor","STOP machine")] if n[1]=="5" else [("Twelve volts, and a motor with only four ohms","Twelve volts, and a heater with only four ohms"),("[\"motor\", \"12 V","[\"small heater\", \"12 V"),("And a strong motor, thirty six watts","And a small heater, thirty six watts")] if n[1]=="0" else [("for motors, sensors and screens","for lamps, sensors and screens")] if n[1]=="1" else [("commands for lamps, motors, or screens","commands for lamps, fans, or screens")] if n[1]=="3" else [("There are motors, and sparks","There are engines, and sparks")] if n[1]=="6" else [])

p=D/"n8_board.py"; s=p.read_text(); s=re.sub(r'O\("motor", ("[^"]*"), (-?[\d.]+), (-?[\d.]+), s=[\d.]+[^)]*\)',r'O("mo", \1, \2, \3, s=0.8, m="engine")',s); assert 'O("motor"' not in s; p.write_text(s)
