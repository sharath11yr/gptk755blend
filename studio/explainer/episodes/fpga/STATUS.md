# FPGA course (Artix-7 XC7A35T on the Arty A7)
Viewer starts from zero. First the real board from outside, then every part on it opened, then into the chip (true map from fpgdie.json), no block diagrams. 23 parts.
Order for the final join:
f00_look b1_parts b2_clock b3_power b4_load b5_memnet b6_touch f01_zero f02_what f03_city f04_lut f05_slice f06_roads f07_memdsp f08_pins f09_config f10_verilog f11_timing f12_blink f13_projects f15_joined a1_pro f14_world
Kits: `src/course/fpg.tsx` (chip, board), `src/course/fpgb.tsx` (board parts, opened). Helpers: `lesson.py`. Model galleries: `gal.py`, `gal2.py`, `gal3.py`. Circuits in `verilog/` are simulated (tb.v, adv.v).
Voice and drawing: `fpga.yml` in gptk753c, release `fpga-course`; several parts one after another: `course_line.yml`.
Spoken text of a voiced part must not change; pictures and labels may.
Upload (private): `fpga_upload.yml` in aptk752zx. Text: info.json, thumb.jpg.
