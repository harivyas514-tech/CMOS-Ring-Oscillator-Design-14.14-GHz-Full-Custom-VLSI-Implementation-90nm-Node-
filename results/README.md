# Results and provenance

- peak_markers.csv: user-reported waveform peak coordinates from the schematic run, not a raw waveform export.
- assumptions.json: illustrative analytical model inputs, not PDK-extracted values.

The measured frequency is based on two early periods. Record several cycles after startup (for example after 1 ns) to check steady-state behavior. No raw supply-current trace has been supplied.

## Supply current CSV format

Export the transient current at the positive terminal of the voltage source from ViVA. Convert the exported columns to these exact headers:

```text
time_s,current_a
```

Use seconds and amperes, strictly increasing timestamps, and retain the actual sign. By default the analysis assumes the current convention is positive into the source, so delivered power is -VDD × I. Use --current-csv and --current-direction delivered if your exported current is already positive when supplied to the circuit. The series must cover the requested integration window. No artificial sample data is included.

The script interpolates interval endpoints and computes the average via trapezoidal integration; this handles uneven sample spacing. Upload the actual waveform and current exports here after checking that they do not contain sensitive information.
