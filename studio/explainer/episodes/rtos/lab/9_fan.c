/* the project: a smart fan with 5 tasks. The hardware (sensor, fan, screen) is simulated here, the RTOS part is real */
#include "lab.h"
#include "event_groups.h"
QueueHandle_t temps; SemaphoreHandle_t i2c; EventGroupHandle_t alive; TaskHandle_t button;
volatile int t10 = 320, fan, boost, shown = -1, fed; /* temperature x10, fan 0..100 %, boost seconds */
unsigned ms(void) { return us() / 1000; }
void button_isr(void) { BaseType_t w = 0; static int k; if (++k == 1) { vTaskNotifyGiveFromISR(button, &w); portYIELD_FROM_ISR(w); } }
void Sensor(void *p) { TickType_t t = xTaskGetTickCount(); for (;;) { xSemaphoreTake(i2c, portMAX_DELAY); busy(300); int v = t10; xSemaphoreGive(i2c); xQueueSend(temps, &v, 0); xEventGroupSetBits(alive, 1); vTaskDelayUntil(&t, 100); } }
void Control(void *p) { int v; for (;;) { xQueueReceive(temps, &v, portMAX_DELAY); busy(150); int f = v < 280 ? 0 : v > 380 ? 100 : 30 + (v - 280) * 70 / 100; if (boost) f = 100; if (f != fan) { fan = f; } xEventGroupSetBits(alive, 2); } }
void Button(void *p) { for (;;) { ulTaskNotifyTake(1, portMAX_DELAY); boost = 1; fan = 100; say("%5u ms  button: boost\n", ms()); } }
void Screen(void *p) { for (;;) { xSemaphoreTake(i2c, portMAX_DELAY); busy(25000); xSemaphoreGive(i2c); say("%5u ms  screen: %d.%d C  fan %d %%\n", ms(), t10 / 10, t10 % 10, fan); xEventGroupSetBits(alive, 4); vTaskDelay(500); } }
void Dog(void *p) { for (;;) { EventBits_t b = xEventGroupWaitBits(alive, 7, 1, 1, 2000); if (b == 7) fed++; else say("%5u ms  somebody hangs! bits %u\n", ms(), (unsigned) b); } }
void World(TimerHandle_t x) { t10 += fan < 50 ? 2 : -3; }                 /* the room: gets warmer, the fan cools */
#ifdef TRACE
volatile unsigned tn; struct tr tb[400];
void End(void *p) { vTaskDelay(1242); unsigned n = tn; for (unsigned i = 0; i < n; i++) if (tb[i].t < 32000 || tb[i].t > 1198000) say("%8u us  %s\n", tb[i].t, tb[i].n); stop(); }
#else
void End(void *p) { char s[500]; vTaskDelay(3000); vTaskGetRunTimeStats(s); say("dog fed: %d times\n%s", fed, s); stop(); }
#endif
int main(void) {
    temps = xQueueCreate(4, sizeof(int)); i2c = xSemaphoreCreateMutex(); alive = xEventGroupCreate();
    xTaskCreate(Button, "Button", 512, 0, 4, &button); xTaskCreate(Control, "Control", 256, 0, 3, 0); xTaskCreate(Sensor, "Sensor", 256, 0, 3, 0);
    xTaskCreate(Screen, "Screen", 512, 0, 1, 0); xTaskCreate(Dog, "Dog", 512, 0, 2, 0); xTaskCreate(End, "End", 512, 0, 5, 0);
    xTimerStart(xTimerCreate("room", 100, 1, 0, World), 0); press_every(1234567); vTaskStartScheduler();
}
