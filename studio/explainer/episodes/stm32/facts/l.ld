MEMORY { FLASH (rx) : ORIGIN = 0x08000000, LENGTH = 64K  RAM (rwx) : ORIGIN = 0x20000000, LENGTH = 20K }
_estack = ORIGIN(RAM) + LENGTH(RAM); ENTRY(Reset_Handler)
SECTIONS { .isr : { KEEP(*(.isr)) } > FLASH .text : { *(.text*) *(.rodata*) . = ALIGN(4); } > FLASH _si = LOADADDR(.data);
.data : { _sd = .; *(.data*) . = ALIGN(4); _ed = .; } > RAM AT> FLASH .bss : { _sb = .; *(.bss*) *(COMMON) . = ALIGN(4); _eb = .; } > RAM }
