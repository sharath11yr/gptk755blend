# abbr.sh file...  spoken abbreviations are written together (the voice says a single capital A as "uh")
sed -i -E 's/\bS T M thirty/STM thirty/g; s/\bA D C/ADC/g; s/\bD M A/DMA/g; s/\bC P U/CPU/g; s/\bS S D/SSD/g; s/\bP L L/PLL/g; s/\bA P B/APB/g; s/\bE N R/ENR/g; s/\bC D,/CD,/g; s/\bS T\b/ST/g; s/\bS RAM/SRAM/g; s/\bG P I O/GPIO/g' "$@"
