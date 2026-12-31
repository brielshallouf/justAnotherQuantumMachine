# justAnotherQuantumMachine

A do-it-yourself linear ion trap, with the long-term aim of holding up to ten ions for simple quantum experiments.

> **Status: design only.** Nothing here has been built, powered or tested. Have someone qualified in RF, laser and vacuum work check it before you use any of it.

## What's here

| Folder | Contents |
|---|---|
| [`trap/step`](trap/step) | CAD files for the blade trap: the assembly and each made part |
| [`trap/print`](trap/print) | A plastic copy for checking fit only |
| [`trap/source`](trap/source) | Editable source text for the CAD model |
| [`sim`](sim) | A small Python estimate of whether ten ions stay trapped |
| [`docs`](docs) | Doppler cooling options and safety notes |

## The trap

- Four tapered blades sit 2 mm from the ions. One opposite pair carries RF, and the other pair is DC.
- Two hollow end electrodes, 10 mm apart, leave a path for a laser along the axis.
- Two compensation rods help cancel stray fields.
- It is about 83 mm across and 90 mm long, to go end-first into a 100 mm chamber opening.
- It has slotted feet and no base or enclosure. The chamber mount is not decided.
- A 4 mm gauge rod sets the blade spacing during assembly.

## Estimates

From `python sim/ten_ions.py`, with three runs of ten ions at each voltage:

| Ion | Drive | RF peak | Held | Trap depth | Sideways frequency |
|---|---|---|---|---|---|
| Calcium-40 | 3 MHz | 100 V | 30 of 30 | 3.6 eV | 330 kHz |
| Barium-138 | 1.6 MHz | 100 V | 30 of 30 | 3.6 eV | 180 kHz |

The simulation assumes perfect alignment, perfect vacuum, steady cooling and ions that start inside the trap.

## Before you build

Read [`docs/safety.md`](docs/safety.md). Never power the plastic copy or put it in a pumped-down chamber.

## Open decisions

- Ion: calcium or barium. Barium looks cheaper to cool.
- Chamber mounting.
- Milling steps for the 3018 prototype and wiring for the RF drive.
