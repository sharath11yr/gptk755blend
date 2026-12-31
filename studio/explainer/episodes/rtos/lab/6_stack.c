/* a stack that is too small, and how to measure the right size */
#include "lab.h"
#define SIZE 520   /* the stack has 128 words = 512 bytes. MODE 0: free memory below it, MODE 1: the card of another task is below it */
void Good(void *p) { char b[200]; memset(b, 1, 200); __asm volatile("" :: "r"(b)); say("Good: %u of 512 words were never used\n", (unsigned) uxTaskGetStackHighWaterMark(0)); for (;;) vTaskDelay(1000); }
void Wild(void *p) { volatile char b[SIZE]; for (int i = 0; i < SIZE; i++) b[i] = 1; for (;;) vTaskDelay(10); }
int main(void) { xTaskCreate(Good, "Good", 512, 0, 2, 0); if (!MODE) pvPortMalloc(400); xTaskCreate(Wild, "Wild", 128, 0, 1, 0); vTaskStartScheduler(); }
