# Physical layout and verification

Layout work was reported for the inverter, but the final Cadence database and sign-off results are not available. Do not describe this project as a verified post-layout implementation yet.

## Inverter layout checklist

- [ ] PMOS and NMOS devices match the schematic W/L.
- [ ] Shared gate poly receives Metal1 access through an approved PDK contact.
- [ ] Both drain terminals connect to out and both sources connect to their respective supply rails.
- [ ] PMOS n-well has a compatible n+ well tie connected to VDD.
- [ ] NMOS p-substrate or p-well has a compatible p+ tie connected to GND.
- [ ] Pins in, out, vdd and gnd match actual schematic naming.
- [ ] No supply short or accidental input/output short.
- [ ] DRC passes using the actual gpdk090 rule deck.
- [ ] LVS passes against the schematic.

Use PDK-provided contacts, implant and well layers; don't guess minimum dimensions. If a tap cell does not exist, consult the PDK rules and approved contact generators.

## Ring oscillator layout

Instantiate three verified inverter layouts. Connect INV1 output to INV2 input, INV2 output to INV3 input, and INV3 output to INV1 input. Connect all VDD and ground rails. Use an upper metal layer and approved vias for the feedback route if needed. Repeat DRC/LVS at the top level.

## Extraction

Run the available PDK-compatible RC extraction flow, select the verified extracted view from the testbench, and repeat the exact schematic transient test. Record post-layout period, frequency, delay and average power separately. The external 1 fF capacitor belongs to the testbench unless intentionally included in the physical DUT.

Store original layout screenshots and allowed user-created layout exports here. Do not distribute proprietary PDK or rule files.
