#pragma once
#include <string.h>
#include "FreeRTOS.h"
#include "task.h"
#include "queue.h"
#include "semphr.h"
#include "timers.h"
void press_every(unsigned u); void stop(void); void say(const char *f, ...);
#ifndef MODE
#define MODE 0
#endif
/* keep the processor busy for n microseconds of its own work */
static inline void busy(unsigned n) { for (volatile unsigned i = 0; i < n * LOOPS / 100; i++); }
