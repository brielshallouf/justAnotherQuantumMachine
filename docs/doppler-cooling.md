# Doppler cooling on a budget

Prices were checked on 30 December 2026. Totals marked "estimate" are rough guesses, not quotes.

## Which ion

| | Calcium-40 | Barium-138 |
|---|---|---|
| Cooling laser | 397 nm | 493 nm |
| Repump laser | 866 nm | 650 nm |
| Cooling diode | 390-400 nm Nichia part: no retail stock or price found [1] | Sharp GH04850B2G sorted to 491-494 nm: $25 [2] |
| Loading lasers | 423 nm and about 375 nm | 791 nm and a pulsed 337 nm in one lab [3] |

Barium looks like the cheaper ion to start with.

## Three ways to build the lasers

1. **Temperature-tuned bare diodes: about $1,000-2,000 for two (estimate).** A hobbyist ran a 493 nm diode at about 3.6 C and a salvaged DVD diode at about -20 C for 650 nm [4]. They have not reported cooling ions with it. A free-running diode's color spread can be wider than the ion's line, so this looks marginal for the cooling laser.
2. **Grating-stabilized diode lasers: about $3,000-5,000 for two (estimate).** A 3D-printed 780 nm design cost $588 in parts, without the current driver or temperature controller, and measured a 1.7 MHz linewidth [5]. It needs other diodes and gratings for barium.
3. **Commercial lasers:** a 2011-era paper gave $20,000-30,000 each [6].

A homemade 493 nm laser has cooled barium ions in a research lab, alongside a commercial 650 nm one [3].

## Wavelength reference

A barium hollow cathode lamp gives both lasers a signal to lock to [4]. New lamps were listed from about $176 [7] to $438 [8].

## Suggested first milestone

Build the 493 nm laser and lock it to the lamp on a bench. It needs no vacuum chamber or trap, so it tests a hard part of the project early.

## Sources

1. https://shop.laserdiodesource.com/shop/390nm-400nm-120mw-to-can-nichia
2. https://laserland.com/product/491-494nm-488nm-55mw-sky-blue-laser-diode-ld-gh04850b2g/
3. https://arxiv.org/abs/2603.20956
4. http://193thz.com/lasercool2.html
5. https://arxiv.org/abs/2009.10535
6. https://www.researchgate.net/publication/263839435_Development_of_an_ultra-stable_low-cost_diode_laser_system
7. https://selectumllc.com/b/lab-equipment-supplies/hollow-cathode-lamps
8. https://www.bucksci.com/products/barium-ba-hollow-cathode-lamp
