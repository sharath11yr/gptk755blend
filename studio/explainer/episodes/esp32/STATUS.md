# ESP32 course (separate video, owner's wish)
- 10 parts: e1_what_is_esp32, e2_architecture, e3_memory, e4_boot_and_blink, e5_helpers, e6_radio, e7_rtos, e8_sleep_safety, e9_projects, e10_connected. About 80 minutes.
- Voice, render, join: workflow `esp32.yml` in gptk753c (stages voice, render, final; release `esp32-course`). It reads this branch.
- Tools: `COURSE=esp32 bash tools/est1.sh <part>`, pictures `bash tools/shots.sh <part> 0.93`, openings `tools/opall.sh`.
- Sources: Espressif ESP-IDF v5.3 manual and header files on GitHub (memory map, startup, partitions, NVS, GPIO, FreeRTOS, watchdogs, sleep, OTA), ESP32 datasheet.
- Upload private: `esp32_upload.yml` in aptk752zx, state/esp32_course.json. Public only when the owner says yes.
- Do not change the spoken text of a part after its voice is made; pictures may change.

DONE: all 10 parts rendered and checked, joined (1:11:04) and uploaded as PRIVATE: https://youtu.be/kqf-FYd3DbY . Public only when the owner says yes.

VERSION 2 (owner's wish: from the base, and everything inside): 3 new parts e0_from_zero, e0b_first_program, e9b_inside, and a new opening of e1. Order: e0, e0b, e1..e9, e9b, e10. e0 is made by episodes/make_zero.py. Uploads with state/esp32_course_v2.json; the old video stays private until the owner decides.

DONE: new version from the base joined (1:39:22, 13 chapters) and uploaded as PRIVATE: https://youtu.be/jqauTNxao1s (first version kqf-FYd3DbY stays private until the owner decides).

PUBLIC since the owner's wish (the owner says KiCad and ESP32 are released).
