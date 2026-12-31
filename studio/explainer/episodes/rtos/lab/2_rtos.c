/* WITH FreeRTOS: the same three jobs as three tasks */
#include "lab.h"
TaskHandle_t lamp; volatile unsigned pressed_at; volatile unsigned reads, n, worst, pic;
void button_isr(void) { BaseType_t w = 0; pressed_at = us(); vTaskNotifyGiveFromISR(lamp, &w); portYIELD_FROM_ISR(w); }
void Lamp(void *p) { for (;;) { ulTaskNotifyTake(1, portMAX_DELAY); unsigned d = us() - pressed_at; if (d > worst) worst = d; if (n++ < 6) say("button -> lamp after %u us\n", d); } }
void Sensor(void *p) { TickType_t t = xTaskGetTickCount(); for (;;) { reads++; vTaskDelayUntil(&t, 10); } }
void Screen(void *p) { for (;;) { busy(200000); pic++; } }
void End(void *p) { vTaskDelay(2000); char b[500]; vTaskGetRunTimeStats(b); say("worst answer: %u us, sensor reads in 2 s: %u of 200, pictures: %u\n%s", worst, reads, pic, b); vTaskList(b); say("%s", b); stop(); }
int main(void) { xTaskCreate(Lamp, "Lamp", 256 + 200, 0, 3, &lamp); xTaskCreate(Sensor, "Sensor", 256, 0, 2, 0); xTaskCreate(Screen, "Screen", 256, 0, 1, 0); xTaskCreate(End, "End", 600, 0, 4, 0); press_every(130000); vTaskStartScheduler(); }
