# Technical report: Three-stage CMOS ring oscillator

**Author:** Hari Vyas (23BEC063), Nirma University

## Abstract

A three-stage CMOS ring oscillator is designed and characterized using Cadence Virtuoso and gpdk090. With a nominal testbench supply of 1.2 V and an explicit 1 fF load on the third-stage output, the reported transient waveform peak coordinates yield an oscillation frequency of 14.14 GHz and an average inverter delay of 11.79 ps. An illustrative analytical model estimates 17.87 GHz, giving a frequency deviation of about 21%. Total average supply power and post-layout performance remain unverified.

## Objective

Demonstrate odd-stage feedback oscillation, characterize frequency and average propagation delay, and compare a first-order analytical model with transistor-level simulation.

## Methodology

Design the static CMOS inverter using 400 nm NMOS and 1 µm PMOS, both with 100 nm channel length. Connect three inverters in a closed loop. Configure startup node initial conditions and a 5 ns conservative transient run with the explicit output load. Obtain period from waveform peak separation. Calculate average stage delay from the period and stage count. Analyze average supply current separately.

## Findings

The user-reported peak times of 50.278, 121.665 and 191.759 ps give an average period of 70.7405 ps. The reported output swing is approximately 0.03–1.17 V. These observations are from schematic-level simulation; an extended steady-state waveform and per-device rise/fall timing are recommended for confirmation.

| Metric | Analytical | Schematic |
|---|---:|---:|
| Frequency | 17.87 GHz | 14.14 GHz |
| Period | 55.96 ps | 70.74 ps |
| Average delay | 9.33 ps | 11.79 ps |
| Dynamic power | 0.301 mW | Not measured separately |
| Total power | 0.346 mW (illustrative) | Not measured |

The table uses rounded hand calculations; the full-precision Python script returns about 17.90 GHz and 21.0% deviation. See [calculations](calculations.md) for assumptions and derivation. Analytical and measured values must not be interchanged.

## Limitations and next steps

The model is not extracted from the actual PDK, and the waveform markers cover only two early periods. Validate the PDK-approved supply range, obtain steady-state data, measure supply power, and complete layout DRC/LVS and post-layout extraction. Upload authentic screenshots and results.

## Conclusion

The schematic simulation is consistent with oscillation in a three-inverter feedback loop at approximately 14.14 GHz. The analysis demonstrates the relationship between capacitance, inverter delay and oscillation frequency, while highlighting the limits of an assumed first-order model. No verified post-layout or power claim is made.
