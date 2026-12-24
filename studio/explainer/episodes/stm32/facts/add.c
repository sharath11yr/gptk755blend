volatile int c; int main(void){int a=5,b=3; __asm volatile("movs r0,#5\n movs r1,#3\n adds r0,r0,r1\n");for(;;);}
