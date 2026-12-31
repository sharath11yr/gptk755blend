/* deadlock: two keys, taken in a different order. MODE 1: the same order */
#include "lab.h"
SemaphoreHandle_t a, b; int ok;
void T1(void *p) { for (;;) { xSemaphoreTake(a, portMAX_DELAY); vTaskDelay(2); xSemaphoreTake(b, portMAX_DELAY); ok++; xSemaphoreGive(b); xSemaphoreGive(a); vTaskDelay(1); } }
void T2(void *p) { SemaphoreHandle_t x = MODE ? a : b, y = MODE ? b : a; for (;;) { xSemaphoreTake(x, portMAX_DELAY); vTaskDelay(2); xSemaphoreTake(y, portMAX_DELAY); ok++; xSemaphoreGive(y); xSemaphoreGive(x); vTaskDelay(1); } }
void End(void *p) { char t[300]; vTaskDelay(1000); vTaskList(t); say("rounds in 1 s: %d\n%s", ok, t); stop(); }
int main(void) { a = xSemaphoreCreateMutex(); b = xSemaphoreCreateMutex(); xTaskCreate(T1, "T1", 256, 0, 1, 0); xTaskCreate(T2, "T2", 256, 0, 1, 0); xTaskCreate(End, "End", 512, 0, 3, 0); vTaskStartScheduler(); }
