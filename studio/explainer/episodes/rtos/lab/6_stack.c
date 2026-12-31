/* a stack that is too small, and how to measure the right size */
#include "lab.h"
void Good(void *p) { char b[200]; memset(b, 1, 200); __asm volatile("" :: "r"(b)); say("Good: %u of 256 words were never used\n", (unsigned) uxTaskGetStackHighWaterMark(0)); for (;;) vTaskDelay(1000); }
void Bad(void *p) { volatile char b[600]; for (int i = 0; i < 600; i++) b[i] = 1; for (;;) vTaskDelay(10); }
int main(void) { xTaskCreate(Good, "Good", 256, 0, 2, 0); xTaskCreate(Bad, "Bad", 128, 0, 1, 0); vTaskStartScheduler(); }
