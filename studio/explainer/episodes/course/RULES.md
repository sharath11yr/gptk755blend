# How every lesson is made

0. The student: starts from zero, and we take them up to the advanced level. Diploma and engineering students both. Never use a word that no earlier lesson (or this one) has explained. Follow the order of the websites, from the base up.
1. One topic, one video. The topic list comes from both websites; nothing is left out.
2. Order: hook, topic step by step, worked examples, 2 to 3 real-world examples of how the thing really works, common doubts, practice.
   - **Several numbers for every method (owner, 24 December 2026).** One example is not enough. Every method and every circuit that calculates is shown with at least three different numbers, and each one is worked through bit by bit, with the start, the direction and every carry visible: an easy one, one with a special case (a carry that runs through, a borrow, a zero), and a bigger or surprising one. The student must be able to say what happens next before the picture shows it.
   - **Every lesson has new applications** that make the student say "I did not know that". Never the same one twice: APPLICATIONS.md lists the used ones and the ideas.
   - **Common doubts are part of every lesson** (3 to 4 of them, `L.doubts(...)`). Heading "Common doubt: ...", never "shy". Every doubt is shown with something to count, stack, weigh or see breaking (src/course/doubts.tsx), never answered with text.
   - **Always show the direction.** When a method runs over digits, the student must see where it starts, which way it goes, and which digit is being used now (start: MSB, arrow, pointer). Say it too.
   - **Show, do not write.** Every idea is explained with something the student can see moving (balls, blocks, towers, a real device), and with an example. Text on the screen is only for numbers, short labels and the answer. A scene that is only text is not allowed.
3. **Nothing to memorize.** Every method must be easy enough that a student can rebuild it from one small idea.
   - If the usual textbook method is long, or needs a table or big numbers, teach the easier method, on the same example, so the student sees the same answer.
   - Always say why it works, in one or two sentences.
   - If a table is needed (codes, truth tables, flip-flops), show how to build it, not how to learn it.
   - Mention the textbook method too, because exams ask for it, and let the student choose.
4. Easy words, like a teacher in a classroom. Every answer is checked at the end.
5. Numbers and pictures must look professional.

Easy methods used so far:
- any base to decimal: multiply by the base, add the next digit (no weights)
- decimal to binary: pay with coins (128, 64, 32 ... just doubling)
- octal and hex digits: only 8, 4, 2, 1
- octal to hex: same bits, new groups

## 6. Never talk over an empty stage
Every scene shows its picture from the first second. `L.opening(early=[...])` puts the first object on stage at once; `pre={...}` shows an opening picture while the topic is introduced. Before a lesson is rendered, `node course_openings.mjs <out> <props.json>` must report 0 empty. It looks at every scene start and at every later sentence just before its first picture. `"scene.2"` in the early list brings the first picture of sentence 2 (counted from 0) at once. After the render, `course_empty.py` lists every second without a picture.
Pictures can be changed without recording again: the render takes the newest sets from the lesson file (`course_sync.py`). Only a changed script needs a new voice.

## 7. Publishing (approved by the owner on 23 December 2026)
- One or two long lessons a day, plus 2 to 3 Shorts, scheduled on YouTube; the same Shorts go to Instagram as Reels. Every video is checked (frames, length, sound) before it is scheduled.
- Length is free: 15 to 20 minutes or more is fine if the topic needs it. Never hurry, accuracy first.
- Shorts are made separately, never cut from the long video: one example per Short, as many Shorts as the lesson has examples (5, 10, 15). The first second shows the question, the end shows the answer clearly. Up to 60 seconds.
- **Real means really used.** A scene may be called "Real example" only if the circuit or the idea is really used in that thing (checked on a source). Something that only behaves in the same way (two leaning cards, a slap bracelet, a trapeze) is a comparison and is called "The same idea in ...". Every lesson has at least two real examples; comparisons come on top.
- **Show exactly where.** At least one real example of every lesson goes into the machine and points at the place where the topic sits: which part of a processor, memory, phone or meter, with the real codes, numbers or part names (for example the real binary codes of a small 8085 program, and the program counter that remembers the line). Everyday pictures are only a help for understanding, never the only application.
- **Draw a circuit exactly like the figure in the exam (owner, 25 December 2026).** Inputs and the clock triangle on the left side, outputs on the right side. The name of an output (Q1, Q0) stands on its own wire, never under a number inside of the box, and the value now stands on that wire, too. The student must be able to follow with a finger where every wire begins and where it ends. Compare the drawing with the original figure before the render.
- **GATE questions (owner, 25 December 2026, after two samples):** no story, no game, no invented characters: "just time waste". Show the question and the correct circuit at once, read the circuit wire by wire, give the small rules of the parts, then solve it clock cycle by clock cycle, one thing at a time, slow voice (0.88). Then the answer, the pencil method, the common mistake, other starting values, one real use, one doubt, practice. Never say or show "one question, one video" in a video.

## What the owner's reference video does well (helicopter Reel, 25 December 2026): for the GATE videos from gq019 on and all new Shorts
1. One thing stays on the stage from the start to the end, and it only grows or changes. No new picture for each sentence.
2. Every new step answers a problem that the viewer has just SEEN (it goes wrong, then comes the part or the rule that repairs it). No rule without its reason.
3. Let the wrong way run first, for a few seconds, and show what breaks.
4. Only the part that is spoken about has the strong colour, everything else stays quiet. Few words on the screen, one of them yellow.
5. A comparison from daily life only where it helps, short, and then it goes away.
Do not copy its drawings or its story. Our look, voice and "no invented characters" stay.

## No scene with words only (1 January 2027)
Every whiteboard needs a picture of the thing that is being talked about. `pics.py` turns a table of words into columns with 3D things (what stands where: `picsdata.py`; the things: `src/course/propkit.tsx`, `powkit.tsx`). The spoken text stays the same, so no new voice. No toy figures in long lessons (owner: "it should not be a cartoon"). Done: Analog 15 to 185. For others: (add `VIS[n]`, run the lesson script, look at stills), then Digital.

**No empty start (1 January 2027):** `fill` in pics.py puts the first picture on the stage from the beginning when nothing but small grey words would stand there for more than 7 spoken words.
