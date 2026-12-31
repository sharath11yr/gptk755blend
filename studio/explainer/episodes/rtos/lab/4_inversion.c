/* priority inversion. MODE 0: binary semaphore, 1: mutex (lends the priority) */
#include "lab.h"
SemaphoreHandle_t key;
void Low(void *p) { xSemaphoreTake(key, portMAX_DELAY); busy(20000); xSemaphoreGive(key); for (;;) vTaskDelay(1000); }
void Mid(void *p) { vTaskDelay(8); busy(300000); for (;;) vTaskDelay(1000); }
void High(void *p) { vTaskDelay(5); unsigned t = us(); xSemaphoreTake(key, portMAX_DELAY); say("High waited %u ms for the key\n", (us() - t) / 1000); stop(); }
int main(void) {
#if MODE
    key = xSemaphoreCreateMutex();
#else
    key = xSemaphoreCreateBinary(); xSemaphoreGive(key);
#endif
    xTaskCreate(Low, "Low", 256, 0, 1, 0); xTaskCreate(Mid, "Mid", 256, 0, 2, 0); xTaskCreate(High, "High", 512, 0, 3, 0); vTaskStartScheduler(); }
