# Circuit design

## Inverter cell: inv

| Device | Drain | Gate | Source | Bulk | W | L |
|---|---|---|---|---|---|---|
| PMOS | out | in | vdd | vdd | 1 µm | 100 nm |
| NMOS | out | in | gnd | gnd | 0.4 µm | 100 nm |

Use gpdk090 nmos1v and pmos1v. Match symbol pin names and net naming to your actual schematic; Cadence may use global power names.

## Top cell: ring_osc_top

| Instance | Input | Output |
|---|---|---|
| INV1 | out3 | out1 |
| INV2 | out1 | out2 |
| INV3 | out2 | out3 |

Connect all power pins to the same VDD and ground. Create a top-level symbol exposing the pins required by your schematic. Output nodes out1 and out2 may be internal; use the correct hierarchy when setting startup initial conditions.

## Testbench

Place the top-level symbol, an analogLib DC source set to 1.2 V, a ground reference, and a 1 fF capacitor between out3 and GND. Use node initial conditions at out1 / out2 as documented in the simulation guide.

The accompanying Spectre file is only a topology reference. Replace model placeholders with the locally generated PDK-compatible device instances and include directives before any attempt to run it. Actual Cadence-generated netlists should be exported separately if redistribution is permitted.
