# Vivado course (Vivado 2026.2, board Arty A7-35T), 18 parts
Windows are drawn by us in `win/` (win.py = generator, w1.py ... w18.py = windows, `shots.py w18 [names]` draws them and saves positions in pos.json; a window name may belong to one file only, shots.py stops otherwise).
Lessons use `Im(window, z=zoom, marks=frames, click=mouse)`; frames and clicks are found by their text. Plan: PLAN.md, facts: FACTS.md.
Order: v01_start v02_project v03_sim v04_synth v05_pins v06_impl v07_board v08_time v09_ip v10_ila v11_bd v12_vitis v13_reports v14_place v15_tcl v16_own v17_menus v18_end
All 18 are written and their pictures checked (about 2 h 5 min). info.json and thumb.jpg are ready, upload with `vivado_upload.yml` in aptk752zx (private).
To do: voices v16-v18, render v01-v09 (in the running line), then a new line for v10-v18, check, join (stage=final), upload.

## Next course after FPGA and Vivado (owner's wish)
Raspberry Pi again, as a new video: understanding it completely, fully with 3D visuals, going inside the board and the chip like the FPGA course (outside first, then every component, then inside), base to advanced. Start only when FPGA and Vivado are finished.
