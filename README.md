# 3-Stage CMOS Ring Oscillator | 14.14 GHz | 90 nm

![Technology](https://img.shields.io/badge/Technology-gpdk090%20%7C%2090nm-205F93)
![EDA](https://img.shields.io/badge/EDA-Cadence%20Virtuoso-AB242E)
![Analysis](https://img.shields.io/badge/Analysis-Spectre%20Transient-256D55)
![Verification](https://img.shields.io/badge/Post--layout-Pending-lightgrey)

A transistor-level CMOS ring oscillator designed using Cadence Virtuoso and the gpdk090 90 nm process design kit. Three CMOS inverters are connected in a closed feedback loop; transient simulation is used to characterize its oscillation frequency and average propagation delay. An analytical RC-delay model provides a first-order comparison.

**Author:** Hari Vyas (23BEC063) · Electronics and Communication Engineering, Nirma University  
**Academic guidance:** Prof. Purvi Patel and Prof. Vijay Savani (as credited in the original repository)

## Highlights

- Three static CMOS inverter stages (six MOSFETs).
- NMOS: 400 nm / 100 nm; PMOS: 1 µm / 100 nm.
- PMOS/NMOS width ratio of 2.5.
- Supply voltage of 1.2 V and 1 fF explicit load on the third-stage output.
- Schematic transient frequency of approximately **14.14 GHz**.
- Average inverter propagation delay of approximately **11.79 ps**.
- Reproducible Python analysis of waveform markers and optional exported supply-current data.
- Analytical comparison with explicitly documented assumptions.

> The reported frequency and delay are from schematic-level simulation. Power has not yet been measured. Physical layout has been worked on, but DRC/LVS, parasitic extraction and post-layout performance are not verified in this repository.

## Architecture

```mermaid
flowchart LR
  A["INV1"] -->|out1| B["INV2"]
  B -->|out2| C["INV3"]
  C -->|out3| A
  C --> L["1 fF load to GND"]
```

Each inverter contains a PMOS pull-up and NMOS pull-down. Both gates share the input and both drains form the output. PMOS bodies are tied to VDD and NMOS bodies to ground.

All three stages share VDD and GND. The third output feeds the first inverter, creating an odd-inversion feedback loop.

## Design specifications

| Parameter | Value |
|---|---:|
| PDK | gpdk090, 90 nm |
| Stages | 3 |
| Supply | 1.2 V |
| NMOS width | 0.4 µm |
| PMOS width | 1.0 µm |
| Channel length | 0.1 µm |
| Wp/Wn | 2.5 |
| Explicit load | 1 fF at out3 |
| Simulation | Spectre transient, 5 ns |
| Accuracy setting | Conservative |
| Startup conditions | out1 = 0 V, out2 = 1 V |

The devices are named nmos1v / pmos1v. Confirm the PDK-approved supply range before treating 1.2 V as a qualified operating point.

## Results

| Metric | Analytical estimate | Schematic simulation |
|---|---:|---:|
| Oscillation period | 55.96 ps | 70.74 ps |
| Frequency | 17.87 GHz | 14.14 GHz |
| Average delay per inverter | 9.33 ps | 11.79 ps |
| Dynamic switching power | 0.301 mW | Not measured separately |
| Total average power | 0.346 mW (illustrative estimate) | Not measured |
| Frequency deviation vs theory | — | ~20.9% |

The table uses the rounded hand calculation; the Python script retains more precision and returns about 17.90 GHz and 21.0% deviation.

The analytical total-power estimate assumes an additional 15% of dynamic power for short-circuit and leakage contributions; it is not a PDK-derived result. For illustration only, a 230 µA average supply current would correspond to 0.276 mW at 1.2 V. Neither value is a measured supply-power result.

Frequency is obtained from three user-reported peak times: 50.278, 121.665 and 191.759 ps. A longer steady-state window is recommended to verify the frequency more precisely.

### Why theory and simulation differ

The analytical model uses assumed oxide thickness, mobility, velocity saturation and capacitance parameters. Spectre uses a detailed transistor model with bias-dependent currents and capacitances and finite input slew. These are plausible contributors to the ~21% frequency deviation, not individually demonstrated causes. Extracted layout parasitics cannot explain a schematic-only result.

## Reproduce the project

1. Build the CMOS inverter and the three-stage feedback schematic in Cadence using [design instructions](design/README.md).
2. Configure and run the transient simulation using the [simulation guide](docs/simulation.md).
3. Compare the waveform markers using the Python script below.
4. Measure supply power using the [measurement guide](docs/simulation.md#average-supply-power).
5. Complete layout verification using the [layout checklist](layout/README.md).

The Cadence database and proprietary PDK are **not included**. A clearly labelled Spectre topology reference is provided, with model placeholders requiring a licensed local PDK. It is not a tested simulator-ready export.

### Run the analysis

Python 3.10+; standard library only. From the repository root:

```bash
python scripts/analyze.py
python -m unittest discover -s tests -v
```

To analyze exported supply current:

```bash
python scripts/analyze.py --current-csv results/supply_current.csv --start-ns 1 --stop-ns 5
```

See [results format](results/README.md) for units and sign conventions.

## Repository structure

```text
.
├── README.md
├── design/
│   ├── README.md
│   └── ring_oscillator.scs.template
├── docs/
│   ├── calculations.md
│   ├── simulation.md
│   └── technical_report.md
├── images/
│   └── README.md
├── layout/
│   └── README.md
├── results/
│   ├── README.md
│   ├── assumptions.json
│   └── peak_markers.csv
├── scripts/
│   └── analyze.py
├── tests/
│   └── test_analysis.py
├── .github/workflows/analysis.yml
└── .gitignore
```

## Verification status

- [x] Three-stage transistor-level architecture documented
- [x] Schematic transient waveform peak times recorded
- [x] Frequency and average stage delay calculated
- [x] First-order analytical model documented
- [ ] Upload original Cadence schematic and waveform images
- [ ] Measure actual average supply power
- [ ] Verify steady-state frequency and individual rise/fall delays
- [ ] Upload original layout evidence
- [ ] Confirm DRC and LVS clean
- [ ] Perform parasitic extraction and post-layout simulation

## References

- J. M. Rabaey, A. Chandrakasan and B. Nikolić, *Digital Integrated Circuits: A Design Perspective*, 2nd ed.
- N. Weste and D. Harris, *CMOS VLSI Design: A Circuits and Systems Perspective*.
- [UMBC Advanced VLSI Design: CMOS Inverter](https://courses.cs.umbc.edu/graduate/CMPE640/Fall21/cpatel2/lectures/lect12_inverter.pdf)
- [MIT 6.012 Cadence tutorial: power measurement](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-fall-2005/612adde7e1b5c93ccb071c19a5f82c0d_cadence_tutrial2.pdf)

Retain the existing repository's MIT license for original project materials. Third-party EDA software, PDK models and rule decks are subject to their own licenses and are not distributed here.
