#!/bin/bash
# bash run.sh 2_rtos [MODE] : builds the program for a Cortex-M3 and runs it in QEMU. K = folder of the FreeRTOS kernel
cd "$(dirname "$0")"; K=${K:-kernel}; O=${O:-/tmp/rtoslab}; mkdir -p $O; n=$1; m=${2:-0}; T=; [ $n = 8_trace ] && T=-DTRACE; [ $m = trace ] && { T=-DTRACE; m=0; }
arm-none-eabi-gcc -mcpu=cortex-m3 -mthumb -O1 -g -w -DLOOPS=${LOOPS:-560} -DMODE=$m $T -I. -I$K/include -I$K/portable/GCC/ARM_CM3 $n.c board.c hooks.c $K/{tasks,queue,list,timers,event_groups}.c $K/portable/GCC/ARM_CM3/port.c $K/portable/MemMang/heap_4.c -T board.ld -nostartfiles --specs=nano.specs --specs=nosys.specs -o $O/$n.elf 2>&1 | grep -i error
timeout 60 qemu-system-arm -M mps2-an385 -nographic -semihosting -icount shift=5 -kernel $O/$n.elf
