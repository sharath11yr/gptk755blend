# Raspberry Pi course (separate video, owner's wish: complete architecture, end to end)
- 10 parts: r1_what_is_pi, r2_architecture, r3_memory, r4_boot, r5_linux, r6_pins, r7_together, r8_camera_net_ai, r9_projects, r10_connected. Raspberry Pi 5, about 70 minutes.
- Voice, render, join: workflow `rpi.yml` in gptk753c (stages voice, render, final; release `rpi-course`). It reads this branch.
- Tools: `COURSE=rpi bash tools/est1.sh <part>`, pictures `bash tools/shots.sh <part> 0.93`, openings `tools/opall.sh`.
- Sources: Raspberry Pi documentation, Raspberry Pi Linux 6.12 (bcm2712.dtsi, rp1.dtsi, rp1.h, pinctrl-rp1.c, bcm2712_defconfig), raspberrypi.com news, Cortex-A76 numbers from AnandTech and WikiChip. Times marked as examples in the text are typical values.
- Upload private: `rpi_upload.yml` in aptk752zx, state/rpi_course.json. Public only when the owner says yes.
- Do not change the spoken text of a part after its voice is made; pictures may change.

New parts (owner's wish: from the base, and everything inside): r0_from_zero, r0b_first_day, r9b_inside, and a new opening of r1. Order: r0, r0b, r1..r9, r9b, r10. r0 is made by episodes/make_zero.py.

The drawing queue now runs on GitHub: `course_line.yml` in gptk753c draws all remaining parts (Raspberry Pi, ESP32 new version, KiCad) one after another. `tools/course_runs/watchline.sh` checks each finished part. Parts 0, 0b, 1 to 5 are drawn and checked.

DONE: joined (1:28:36, 13 chapters) and uploaded as PRIVATE: https://youtu.be/ND8XW9m3VCo
