#include <systemc.h>
SC_MODULE(Counter) {
  sc_in<bool> clk, rst;
  sc_out<sc_uint<4>> q;
  void step() { q = rst ? sc_uint<4>(0) : sc_uint<4>(q.read() + 1); }
  SC_CTOR(Counter) { SC_METHOD(step); sensitive << clk.pos(); dont_initialize(); }
};
int sc_main(int, char*[]) {
  sc_clock clk("clk", 10, SC_NS, 0.5, 5, SC_NS);
  sc_signal<bool> rst; sc_signal<sc_uint<4>> q;
  Counter c("c"); c.clk(clk); c.rst(rst); c.q(q);
  rst = 1; sc_start(10, SC_NS);
  rst = 0; sc_start(50, SC_NS);
  cout << "q = " << q << endl;
  return 0;
}
