# STM32 course: where the work stands
- 13 parts, all written: s1 what, s2 clock, s3 memory, s4 first program, s5 helpers, s6 protocols, s7 projects, s8 and s9 RTOS, s10 motors and PID, s11 own board, s12 secret corners, s13 start yourself.
- `head.py` and `wiring.py` are the shared helpers (hw = every wire, trip = the way of one value, clockwork = what works at the same time).
- Every part: voice, check, render (one after another, workflow `stm32.yml` in `gptk753c`, release `stm32-course`). Then stage `final` with all 13 names in order, then the private upload (`stm32_upload.yml` in `aptk752zx`).
- DONE: all 13 parts rendered, checked and joined (2:33:31), uploaded as PRIVATE: https://youtu.be/OSbX4J3SjNc . It becomes public only when the owner says yes.
- VERSION 2 (owner: add what was missing, from the very base, whole architecture of chip and RTOS, connect everything): new parts s0_from_zero (first), then after s13: s14_architecture, s15_deeper_wires, s16_rtos_inside, s17_connected. Join all 18 in this order, upload again as private (state/stm32_course_v2.json). The first private upload stays until the owner deletes it.

Version 2 (18 parts, 3:28:10) uploaded as private: https://youtu.be/7eW0Wf4uOQ4 . Public only after the owner's yes. The older private upload OSbX4J3SjNc may be deleted by the owner.

Version 3 (owner: real pictures instead of boxes, no RTOS, no motor part): 14 parts n0 to n13, 2:24:39, uploaded as private: https://youtu.be/eRDEy9pxUVM . Made by `tools/stm32_short.py`, pictures from `show.py`, `pics.py`, `pic.txt` and `src/course/stm2.tsx`. Public only after the owner's yes. The two older private uploads stay until the owner decides.

Version 3 made PUBLIC after the owner's yes (workflow stm32_public.yml in aptk752zx).
