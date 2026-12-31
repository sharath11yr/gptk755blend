/* the heap: how much is left, and what a create call answers when it is empty */
#include "lab.h"
void T(void *p) { for (;;) vTaskDelay(1000); }
void Main(void *p) { say("free at the start: %u\n", (unsigned) xPortGetFreeHeapSize()); int n = 0; while (xTaskCreate(T, "T", 256, 0, 1, 0) == pdPASS) { n++; if (n < 4) say("task %d made, free: %u\n", n, (unsigned) xPortGetFreeHeapSize()); } say("task %d: NO MEMORY, free: %u\n", n + 1, (unsigned) xPortGetFreeHeapSize()); stop(); }
int main(void) { xTaskCreate(Main, "Main", 512, 0, 2, 0); vTaskStartScheduler(); }
