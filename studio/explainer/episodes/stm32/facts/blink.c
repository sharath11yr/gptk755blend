#define R(a) (*(volatile unsigned*)(a))
#define RCC_APB2ENR R(0x40021018)
#define GPIOC_CRH R(0x40011004)
#define GPIOC_BSRR R(0x40011010)
void wait(void){for(volatile int i=0;i<800000;i++);}
int main(void){RCC_APB2ENR|=1<<4;GPIOC_CRH=(GPIOC_CRH&~(0xF<<20))|(2<<20);for(;;){GPIOC_BSRR=1<<29;wait();GPIOC_BSRR=1<<13;wait();}}
