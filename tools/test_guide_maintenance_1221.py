"""Pin the three maintenance corrections, not a new build or outfit."""
from pathlib import Path
import re
import unittest
from build_enhancement_plan import load, validate
from test_journey_counts import count_route, rows

ROOT = Path(__file__).resolve().parents[1]


class MaintenanceCorrections(unittest.TestCase):
    def setUp(self):
        self.html = (ROOT / "index.html").read_text()

    def test_summary_matches_purchase_schedule_by_tree(self):
        names = {"Horizon Walker": "HW", "Deepwood Stalker": "DWS",
                 "Harper Agent": "Harper", "Arcane Archer": "AA"}
        section = self.html.split('id="enhancements-80-ap"', 1)[1].split("</table>", 1)[0]
        pairs = re.findall(r"<td><strong>([^<]+)</strong></td><td><strong>(\d+)</strong></td>", section)
        actual = {names[name]: int(value) for name, value in pairs if name in names}
        for path in ("ordinary", "scourge_dps"):
            self.assertEqual(actual, validate(load(), path)[-1]["spent"])
        self.assertIn("conditional keep-INT Scourge split (41/12/16/11)", section)

    def test_completionist_milestone_matches_route(self):
        journey = rows(self.html)
        prior_epic = sum(int(re.search(r"Heroic race x(\d+)", cells[2]).group(1)) for cells in journey[:11]
                         if "Epic Heart" in cells[3])
        self.assertEqual(prior_epic + 2, 12)
        self.assertIn("After life 39 (second Drow)", journey[11][5])
        self.assertIn("Epic Completionist: +1 Destiny Point", journey[11][5])
        self.assertNotIn("Epic Completionist", journey[13][5])
        self.assertIn("Divine complete: +36 PRR", journey[13][5])
        self.assertEqual(count_route(self.html)["epic"], 18)

    def test_quiver_is_conditional_and_keeps_selected_item(self):
        quiver, = re.findall(r'<tr><td>Quiver</td>[^\n]*?Epic Quiver of Alacrity[^\n]*?</tr>', self.html)
        self.assertIn("20 → 20", quiver)
        self.assertIn("oldid=717902", quiver)
        self.assertIn("+4 Insightful to attack and +6 Insightful to damage on qualifying sneak attacks", quiver)
        self.assertIn("Equipping it also applies −50 Concentration.", quiver)
        self.assertIn("not part of unconditional Accuracy or Deadly totals", quiver)
        self.assertIn("No selected crafting or augments", quiver)
