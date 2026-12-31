# Safety notes

These notes can miss things. Have someone qualified check the trap, its drive, the lasers and the vacuum system.

## Electrical

- Every blade, clamp and screw head is bare metal at the drive voltage. 100 V or 200 V peak RF can shock and cause deep burns.
- Power the trap only inside a closed steel chamber bonded to protective earth. Never run it in open air.
- Use a certified, isolated low-voltage DC supply. Never convert straight from the wall.
- A tuned coil can push a small amplifier far past its set voltage, and a fuse on the supply won't notice. Cap the amplifier and add a voltage pickoff that shuts the drive off:
  - 0.5 mm trap: about 0.5 W, trip above 200 V peak.
  - 2 mm trap: about 0.1 W, trip above 100 V peak.
- Keep the coil in a closed, earthed metal box, ideally with a lid switch that cuts the drive.
- At the DC end, two of the four blade screws are live RF. Mark them, and never wire anything to them.
- Limit each DC line to 60 V and 2 mA, with at least 30 kilohms in series and an RF bypass capacitor to earth, in a shielded box.
- Never leave a DC electrode unconnected while the RF is on.
- Shield every feedthrough on the air side. Unplug the drive before you open the chamber or touch a connector.

## Lasers

- A 55 mW visible beam can permanently damage eyes, and 866 nm light is close to invisible.
- A 532 nm gate laser is far stronger than the cooling lasers. It can burn skin and start fires. Interlock its enclosure and have a laser safety officer check it.
- A beam through the end electrodes leaves the far end, so stop it there too.
- Wear goggles rated for each wavelength in use, enclose the beams, add beam stops and keep other people out of the room.

## Vacuum and materials

- Glass windows can implode. Use rated windows and guards.
- Avoid 360 brass: it contains lead, and brass releases zinc in vacuum. Use copper or 316 stainless steel.
- Barium and calcium react with water and damp air, and many barium compounds are poisonous. Buy small sealed dispensers made for vacuum, never loose metal. Let them cool before opening the chamber, wear gloves and never scrape the deposits.
- Ion pump supplies and hollow cathode lamps run at dangerous voltages.
