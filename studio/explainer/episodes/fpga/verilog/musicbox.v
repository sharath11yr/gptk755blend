module musicbox(input clk50, input lock, input btn, output reg spk);
  (* ram_style = "block" *) reg [19:0] song [0:255];
  initial $readmemh("song.hex", song);
  reg s1=0, s2=0, play=0; reg [7:0] addr=0; reg [19:0] note=0;
  reg [22:0] beat=0; reg [3:0] len=0; reg [15:0] tone=0;
  wire [15:0] half = note[15:0];
`ifndef B
 `define B 6250000
`endif
  always @(posedge clk50) begin
    s1 <= btn; s2 <= s1;
    note <= song[addr];
    if (!lock) begin play <= 0; addr <= 0; end
    else if (!play) begin beat <= 0; len <= 0; addr <= 0; if (s2) play <= 1; end
    else if (note == 0) play <= 0;
    else if (beat == `B-1) begin beat <= 0;
      if (len == note[19:16]) begin len <= 0; addr <= addr + 1; end else len <= len + 1; end
    else beat <= beat + 1;
    if (!play || tone >= half) begin tone <= 0; spk <= play & ~spk; end else tone <= tone + 1;
  end
endmodule
