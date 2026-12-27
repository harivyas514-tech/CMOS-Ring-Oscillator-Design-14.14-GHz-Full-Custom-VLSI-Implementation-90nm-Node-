# Analytical and simulation calculations

All material parameters below are **assumed first-order inputs**, not extracted gpdk090 parameters. They should be replaced with locally verified model values if available.

## 1. Model inputs

VDD = 1.2 V, N = 3, Wn = 0.4 µm, Wp = 1 µm, L = 0.1 µm, Vth magnitudes = 0.3 V. Assume tox = 2.3 nm for both devices, oxide relative permittivity = 3.9, NMOS/PMOS effective mobilities = 200/60 cm²/(V·s), saturation velocities = 1e7/7e6 cm/s.

## 2. Oxide and gate capacitance

Cox = ε0 εr / tox ≈ 15.01 fF/µm².

Cgn ≈ Cox Wn L = 0.6 fF; Cgp ≈ Cox Wp L = 1.5 fF.

With assumed overlap 0.42 fF, junction 0.84 fF, interconnect allowance 0.20 fF, normal-stage CL ≈ 3.56 fF. Third-stage CL ≈ 4.56 fF due to explicit 1 fF load. The interconnect allowance is not an extracted layout value.

## 3. Approximate drive current

Use the illustrative velocity-saturation interpolation:

```text
Ec = 2 vsat / µeff
Vov = VDD - |Vth|
Id/W ≈ Cox vsat Vov² / (Vov + Ec L)
```

Normalize units consistently. Ec,n ≈ 10 V/µm and Ec,p ≈ 23.33 V/µm. Estimated current per width: NMOS ≈ 639.5 µA/µm; PMOS ≈ 263 µA/µm. With the design widths, |Idn| ≈ 255.8 µA and |Idp| ≈ 263 µA. These are estimated drive currents, not supply currents. The interpolation is not a substitute for BSIM or a PDK-calibrated model.

## 4. Delay and frequency

The RC step-response delay to the 50% voltage is ln(2) Req CL. Using the approximation Req ≈ 0.75 VDD/Idsat and ln(2) ≈ 0.69:

```text
tpHL ≈ 0.5175 CL VDD / Idn
tpLH ≈ 0.5175 CL VDD / Idp
tp    = (tpHL + tpLH)/2
```

Normal stages: about 8.53 ps each. Loaded stage: about 10.92 ps. The period is the sum of one high-to-low and low-to-high propagation delay across every stage:

T = 2 × (8.53 + 8.53 + 10.92) ≈ 55.96 ps.

f = 1/T ≈ 17.87 GHz; average tp = T/(2N) ≈ 9.33 ps.

## 5. Simulation calculation

Marker times (ps): 50.278, 121.665, 191.759.

T = (191.759 - 50.278)/2 = 70.7405 ps.

f = 1000/T(ps) ≈ 14.14 GHz; tp = T/(2×3) ≈ 11.79 ps.

Relative frequency deviation = |17.87 - 14.14| / 17.87 × 100 ≈ 20.9%. This is relative to theory. The delay deviation is about 26.4%. Small discrepancies between these rounded values and script output result from retaining full precision in the script.

## 6. Power

Assuming full-swing switching, every output charges once per oscillation cycle.

Total switched capacitance ≈ 11.68 fF.

Pdynamic = Ctotal VDD² f ≈ 0.301 mW at the analytical frequency, or ≈ 0.238 mW at the simulated frequency. An illustrative additional 15% of dynamic power gives analytical total ≈ 0.346 mW; this percentage is explicitly an assumption.

Average supply power = VDD × Iavg for constant VDD. Example only: assumed Iavg = 230 µA gives 0.276 mW. Actual total power remains unmeasured. The difference between these hypothetical totals is not an observed validation error.

## 7. Interpretation

Uncalibrated physical parameters, simplified effective resistance, finite input slew and bias-dependent capacitances can explain deviation. Velocity saturation is already approximated in the current model; detailed short-channel behavior may still differ from Spectre. Layout parasitics are not verified contributors to the schematic simulation. Confirm rise/fall symmetry separately.

## 8. Improve the model

Obtain toxe from the actual NMOS/PMOS model files if allowed; extract drive current using VGS=VDS=VDD for NMOS and corresponding PMOS magnitudes, checking allowed supply. Obtain bias-dependent capacitance and transient waveforms from the actual devices. Do not fit parameters just to match the oscillator result.

Reference: [UMBC CMOS inverter lecture](https://courses.cs.umbc.edu/graduate/CMPE640/Fall21/cpatel2/lectures/lect12_inverter.pdf) (first-order equivalent-resistance model).
