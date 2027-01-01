import re, unittest
from pathlib import Path

class KeyboardNeverUnpairs(unittest.TestCase):
    def test_only_buttons_reach_unpairing(self):
        root = Path(__file__).resolve().parents[1]
        panel = (root / "Panel.qml").read_text()
        calls = re.findall(r"(?<!function )\b(?:root\.)?(?:requestUnpairConfirm|confirmUnpair)\(", panel)
        self.assertEqual(calls, [])
        section = (root / "components/DeviceSection.qml").read_text()
        self.assertIn("onClicked: if (modelData) panel.confirmUnpair", section)
