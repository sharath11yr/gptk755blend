/* the board: vectors, serial port, a clock in microseconds, and a button that is pressed by a hardware timer */
#include <stdarg.h>
#include <stdint.h>
#include <stdio.h>
#define R(a) (*(volatile uint32_t *)(a))
extern uint32_t _estack, _sidata, _sdata, _edata, _sbss, _ebss;
int main(void);
void button_isr(void);
void Reset(void) { uint32_t *s = &_sidata, *d = &_sdata; while (d < &_edata) *d++ = *s++; for (d = &_sbss; d < &_ebss;) *d++ = 0; R(0x40004008) = 1; R(0x40004010) = 16; R(0x40001000) = 0; R(0x40001004) = 0xffffffff; R(0x40001008) = 0xffffffff; R(0x40001000) = 1; main(); for (;;); }
void Bad(void) { for (;;); }
__attribute__((weak)) void SVC_Handler(void) { Bad(); }
__attribute__((weak)) void PendSV_Handler(void) { Bad(); }
__attribute__((weak)) void SysTick_Handler(void) { Bad(); }
__attribute__((weak)) void button_isr(void) {}
static void T0(void) { R(0x4000000C) = 1; button_isr(); }
__attribute__((section(".vec"), used)) void (*const vec[])(void) = {(void (*)(void)) &_estack, Reset, Bad, Bad, Bad, Bad, Bad, 0, 0, 0, 0, SVC_Handler, Bad, 0, PendSV_Handler, SysTick_Handler, Bad, Bad, Bad, Bad, Bad, Bad, Bad, Bad, T0};
unsigned us(void) { return (0xffffffffu - R(0x40001004)) / 25; }          /* timer 1 counts down with 25 MHz */
void work_us(unsigned n) { for (volatile unsigned i = 0; i < n * 3; i++); } 
void press_every(unsigned u) { R(0x40000004) = R(0x40000008) = u * 25; R(0x40000000) = 9; R(0xE000E408) = 5 << 5; R(0xE000E100) = 1 << 8; }
static void put(char c) { while (R(0x40004004) & 1); R(0x40004000) = c; }
void say(const char *f, ...) { char b[600]; va_list a; va_start(a, f); int n = vsniprintf(b, sizeof b, f, a); va_end(a); for (int i = 0; i < n && i < 599; i++) put(b[i]); }
void stop(void) { __asm volatile("mov r0,#0x18\n ldr r1,=0x20026\n bkpt 0xAB"); }
