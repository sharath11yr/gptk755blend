#include "lab.h"
void vApplicationStackOverflowHook(TaskHandle_t t, char *n) { say("STACK OVERFLOW in task %s\n", n); stop(); }
