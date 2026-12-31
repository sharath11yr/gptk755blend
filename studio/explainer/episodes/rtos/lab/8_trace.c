/* who works when: every switch of the scheduler is written down */
#include "lab.h"
volatile unsigned tn; struct tr tb[400]; TaskHandle_t lamp;
void button_isr(void) { BaseType_t w = 0; vTaskNotifyGiveFromISR(lamp, &w); portYIELD_FROM_ISR(w); }
void Lamp(void *p) { for (;;) { ulTaskNotifyTake(1, portMAX_DELAY); busy(500); } }
void Sensor(void *p) { TickType_t t = xTaskGetTickCount(); for (;;) { busy(2000); vTaskDelayUntil(&t, 10); } }
void Screen(void *p) { for (;;) { busy(18000); vTaskDelay(5); } }
void End(void *p) { vTaskDelay(60); unsigned n = tn; for (unsigned i = 0; i < n; i++) say("%6u us  %s\n", tb[i].t, tb[i].n); stop(); }
int main(void) { xTaskCreate(Lamp, "Lamp", 256, 0, 3, &lamp); xTaskCreate(Sensor, "Sensor", 256, 0, 2, 0); xTaskCreate(Screen, "Screen", 256, 0, 1, 0); xTaskCreate(End, "End", 512, 0, 4, 0); press_every(23300); vTaskStartScheduler(); }
