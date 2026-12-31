# KiCad course (separate video, KiCad 10.0.9)
Viewer has never used KiCad. Real program windows + 3D pictures. Two real projects: `project/lamp` (5 V, button, 330 ohm, LED) and `project/stm32board` (USB-C, 3.3 V, STM32F103C8T6, SWD, I2C, UART).
Both are made by the scripts in `tools/` (paths point to the scratchpad work folder); schematic check (ERC) and board check (DRC) are clean.
Plan, 10 parts: 1 what is a board, install, first start / 2 lamp schematic / 3 lamp board / 4 check, Gerber, order / 5 STM32 schematic / 6 placement / 7 tracks, ground plane, EMC / 8 rules, ERC, DRC, design review / 9 factory, BOM, soldering, first power / 10 own symbol and footprint, recap, questions.
Next: window pictures of every step, picture kind for the lessons (new file), then write part 1.

Pictures: `tools/gui.sh` starts the real program on the virtual screen (GDK_DPI_SCALE=1.45), `snap` saves; clean copies are in `public/kicad`. Lessons show them with `Im(...)` from head.py (new picture kind `img` in src/course/shot.tsx: zoom, frames, labels).
Part 1 `k1_start.py` written, pictures checked.

All 10 parts are written and their pictures checked (length about 65 min). Voices run with `kicad.yml` in gptk753c. info.json and thumb.jpg are ready, upload workflow `kicad_upload.yml` is in aptk752zx. Next: render after the Raspberry Pi parts, check each part, final join, private upload.

Parts 1 and 3 drawn and checked. Part 2 must be drawn again after part 10 (label in scene gnd moved), then join and upload.

DONE: part 2 drawn again, joined (57:54, 10 chapters) and uploaded as PRIVATE: https://youtu.be/j7X49tfZ3WU

PUBLIC since the owner's wish (the owner says KiCad and ESP32 are released).
