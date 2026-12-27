# Cadence Virtuoso / Spectre procedure

## Transient setup

1. Open the ring oscillator testbench; Launch → ADE L.
2. Verify the selected gpdk090 model corner, 1.2 V source and 1 fF explicit load.
3. Confirm the safe operating supply specification for nmos1v/pmos1v.
4. Analyses → Choose → tran. Set stop time to 5 ns and accuracy to conservative.
5. Set node initial conditions out1 = 0 V and out2 = 1 V (select the actual hierarchical nodes).
6. Outputs → To Be Plotted → Select On Schematic; select out3. Select the source's positive terminal current for saving as well.
7. Netlist and run. Verify that oscillation persists after startup.

Menu names vary across Cadence versions.

## Frequency and delay

In the waveform viewer zoom into a steady-state interval. Use peak markers or consistent same-direction threshold crossings, preferably across many cycles. Divide the elapsed time between first and last marker by the number of intervening periods. Then f = 1/T, and average stage delay is T/6. For individual tpHL/tpLH use the 50% VDD crossings at the input and output of each inverter. Rise/fall times are separate 10–90% / 90–10% measurements. Equal widths do not prove equal delays.

## Average supply power

1. In ADE choose Tools → Calculator; choose transient current (it).
2. Click the positive terminal of the voltage source in the testbench. The generated expression may be IT("/V0/PLUS"). Keep the actual instance path.
3. Evaluate:

```text
average(clip(-IT("/V0/PLUS") 1n 5n))
```

4. Multiply by supply voltage to obtain average watts:

```text
1.2*average(clip(-IT("/V0/PLUS") 1n 5n))
```

This example assumes the current defined into the source's positive terminal. Verify the sign by plotting it. If the waveform is unavailable, explicitly save the voltage source terminal current in ADE and rerun. If VDD is time-dependent, average instantaneous voltage times delivered current instead.

Example only: 230 µA × 1.2 V = 0.276 mW. Record the actual reading instead. Use the same test interval for comparison and save the waveform/export.

## Troubleshooting SFE-396

"Model has already been defined" usually means duplicate model inclusions. Inspect Setup → Model Libraries and Setup → Simulation Files. Examine the generated netlist include statements; the main gpdk090 model file may include resistor models internally. Keep one coherent set of PDK models for the selected corner, remove redundant entries in ADE, then regenerate the netlist. Do not modify the installed PDK model files or suppress duplicate-definition errors.

## Optional characterization

- VDD sweep, only inside the PDK-supported range.
- PMOS width sweep; compare actual tpHL/tpLH and duty cycle.
- Load sweep; compare frequency and supply power.
- PVT and extracted simulation when verified.

Reference: [MIT 6.012 Cadence power measurement tutorial](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/612adde7e1b5c93ccb071c19a5f82c0d_cadence_tutrial2.pdf).
