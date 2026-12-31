/* two tasks add 1 to the same number, 100000 times each. MODE 0: no protection, 1: mutex, 2: critical section */
#include "lab.h"
volatile unsigned count; SemaphoreHandle_t key; volatile int done;
void Add(void *p) { for (int i = 0; i < 100000; i++) {
#if MODE == 1
        xSemaphoreTake(key, portMAX_DELAY); count++; xSemaphoreGive(key);
#elif MODE == 2
        taskENTER_CRITICAL(); count++; taskEXIT_CRITICAL();
#else
        count++;
#endif
    } done++; vTaskDelete(0); }
void End(void *p) { while (done < 2) vTaskDelay(1); say("expected 200000, got %u, time %u ms\n", count, us() / 1000); stop(); }
int main(void) { key = xSemaphoreCreateMutex(); xTaskCreate(Add, "A", 256, 0, 1, 0); xTaskCreate(Add, "B", 256, 0, 1, 0); xTaskCreate(End, "End", 512, 0, 2, 0); vTaskStartScheduler(); }
