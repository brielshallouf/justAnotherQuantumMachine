# justAnotherQuantumMachine

A do-it-yourself linear ion trap, with the long-term aim of holding up to ten ions for simple quantum experiments.

> **Status: design only.** Nothing here has been built, powered or tested. Have someone qualified in RF, laser and vacuum work check it before you use any of it.

## What's here

| Folder | Contents |
|---|---|
| [`trap-0.5mm`](trap-0.5mm) | **Current design.** Small blade trap for barium, aimed at entangling two ions |
| [`trap-2mm`](trap-2mm) | Earlier, larger blade trap, kept for learning trapping and cooling |
| [`sim`](sim) | Small Python estimates of whether ions stay trapped |
| [`docs`](docs) | Doppler cooling options and safety notes |

## Current design: the 0.5 mm trap

- Four fine blades sit 0.5 mm from the ions. One opposite pair carries RF, and the other pair is DC.
- Two hollow end electrodes sit 3.4 mm apart, and two compensation rods help cancel stray fields.
- It is about 68 mm long and 73 mm across, to go end-first into a 100 mm chamber opening.
- It has slotted feet and no base or enclosure. The chamber mount is not decided.
- 45 degree beam paths from the front and back are clear for cooling and gate lasers.

### Estimates for barium-138 at 9 MHz

From `python sim/ions_small_trap.py`, with three runs of each case:

| Case | Held | Sideways frequency | Frequency along the trap |
|---|---|---|---|
| 2 ions, 200 V RF, 60 V ends | 6 of 6 | 990 kHz | 340 kHz |
| 10 ions, 200 V RF, 15 V ends | 30 of 30 | 1,010 kHz | 170 kHz |

These assume perfect alignment, perfect vacuum, steady cooling and ions that start inside the trap. They do not test entangling.

### Making it

- **Shop only:** the blades, end electrodes and ceramic end plates need CNC and wire EDM to about 0.01 mm. The files in `step-for-shop` use 0.01 mm play. They have no tolerances or surface finishes marked, so agree those with the shop.
- **Hobby CNC:** the copper strap and clamps, plus plastic practice plates that must never be powered.
- **3D print:** a copy for fit and looks only. Its blade edges print blunt.

## Before you build

Read [`docs/safety.md`](docs/safety.md). Never power a plastic copy or put it in a pumped-down chamber.

## Open decisions

- Chamber and mounting. Its windows should line up with the 45 degree beams.
- The 493 nm cooling laser, which can be built and tested first without a trap.
- RF drive circuit and wiring.
