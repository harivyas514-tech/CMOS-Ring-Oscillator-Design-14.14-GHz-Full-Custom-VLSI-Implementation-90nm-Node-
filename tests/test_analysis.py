import json
import unittest
from pathlib import Path
from scripts.analyze import marker_metrics, analytical, average_supply_current


class AnalysisTests(unittest.TestCase):
    def test_markers(self):
        r = marker_metrics([50.278, 121.665, 191.759])
        self.assertAlmostEqual(r["period_ps"], 70.7405)
        self.assertAlmostEqual(r["frequency_ghz"], 14.135, places=2)
        self.assertAlmostEqual(r["average_delay_ps"], 11.7900833333)

    def test_bad_markers(self):
        for times in ([2], [2, 2], [3, 2], [0, float("nan")]):
            with self.assertRaises(ValueError):
                marker_metrics(times)

    def test_theory(self):
        values = json.loads((Path(__file__).resolve().parents[1] / "results/assumptions.json").read_text())
        result = analytical(values)
        self.assertEqual(len(result["stage_delay_ps"]), 3)
        self.assertAlmostEqual(result["load_capacitance_ff"][-1] - result["load_capacitance_ff"][0], 1)
        self.assertAlmostEqual(result["frequency_ghz"], 17.87, delta=0.05)
        self.assertAlmostEqual(result["dynamic_power_mw"], 0.301, delta=0.002)

    def test_constant_current(self):
        self.assertAlmostEqual(average_supply_current([(0, -230e-6), (5e-9, -230e-6)], 1e-9, 5e-9), 230e-6)

    def test_uneven_sampling_interpolation(self):
        data = [(0, 0), (1, 2), (3, 6)]
        self.assertAlmostEqual(average_supply_current(data, 0.5, 2.5, "delivered"), 3)

    def test_outside_range(self):
        with self.assertRaises(ValueError):
            average_supply_current([(0, 0), (1, 1)], 0, 2)


if __name__ == "__main__":
    unittest.main()
