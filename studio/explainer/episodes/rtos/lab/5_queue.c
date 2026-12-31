/* a post box: the sensor sends, the screen receives slowly */
#include "lab.h"
QueueHandle_t box;
void Sensor(void *p) { int v = 20; for (;;) { v++; say("%4u ms  send %d %s\n", (unsigned) xTaskGetTickCount(), v, xQueueSend(box, &v, 0) ? "ok" : "FULL, lost"); vTaskDelay(10); } }
void Screen(void *p) { int v; for (;;) { xQueueReceive(box, &v, portMAX_DELAY); say("%4u ms          got %d\n", (unsigned) xTaskGetTickCount(), v); vTaskDelay(25); } }
void End(void *p) { vTaskDelay(100); stop(); }
int main(void) { box = xQueueCreate(3, sizeof(int)); xTaskCreate(Sensor, "Sensor", 512, 0, 2, 0); xTaskCreate(Screen, "Screen", 512, 0, 1, 0); xTaskCreate(End, "End", 256, 0, 4, 0); vTaskStartScheduler(); }
