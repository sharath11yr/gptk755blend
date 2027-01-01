library ieee;
use ieee.std_logic_1164.all;
use ieee.numeric_std.all;

entity tb is end entity;

architecture sim of tb is
  signal clk : std_logic := '0';
  signal rst : std_logic := '1';
  signal q   : std_logic_vector(3 downto 0);
begin
  dut : entity work.counter port map (clk, rst, q);
  clk <= not clk after 5 ns;
  process begin
    wait for 12 ns;  rst <= '0';
    wait for 50 ns;
    report "q = " & integer'image(to_integer(unsigned(q)));
    assert unsigned(q) = 5 report "wrong!" severity error;
    std.env.finish;
  end process;
end architecture;
