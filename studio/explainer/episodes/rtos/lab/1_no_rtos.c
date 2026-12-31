/* WITHOUT an RTOS: one long loop. Screen 200 ms, sensor every 10 ms, button -> lamp */
#include "lab.h"
volatile unsigned pressed_at, flag;
void button_isr(void) { if (!flag) { pressed_at = us(); flag = 1; } }
int main(void) {
    unsigned reads = 0, n = 0, worst = 0; press_every(130000);
    while (us() < 2000000) {
        reads++;                       /* read the sensor */
        if (flag) { unsigned d = us() - pressed_at; flag = 0; if (d > worst) worst = d; if (n++ < 6) say("button -> lamp after %3u.%u ms\n", d / 1000, d / 100 % 10); }
        busy(200000);                  /* draw the screen */
    }
    say("worst answer: %u ms, sensor reads in 2 s: %u of 200\n", worst / 1000, reads); stop();
}
