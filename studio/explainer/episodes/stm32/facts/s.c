extern unsigned _estack,_si,_sd,_ed,_sb,_eb; int main(void); void Reset_Handler(void){unsigned*s=&_si,*d=&_sd;while(d<&_ed)*d++=*s++;d=&_sb;while(d<&_eb)*d++=0;main();for(;;);}
__attribute__((section(".isr"),used)) void* const v[]={&_estack,Reset_Handler};
