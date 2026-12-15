import importlib.util
from collections import Counter
from pathlib import Path
import subprocess
import sys
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "render_landscape", ROOT / "scripts/render_landscape.py"
)
render = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(render)
SVG = "{http://www.w3.org/2000/svg}"
HREF = "{http://www.w3.org/1999/xlink}href"


class LandscapeTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.orgs = render.load_organizations()
        cls.rows = render.load_rows(cls.orgs)

    def test_figures_partition_works_and_keep_source_links(self):
        tracks_in_figures = Counter(
            track for track_ids, *_ in render.FIGURES.values() for track in track_ids
        )
        self.assertEqual(tracks_in_figures, Counter(render.TRACKS.keys()))
        for filename, config in render.FIGURES.items():
            root = ET.fromstring(render.figure(self.rows, self.orgs, *config))
            anchors = root.findall(f".//{SVG}a")
            expected = Counter(
                (row["name"], row["url"]) for row in self.rows if row["track"] in config[0]
            )
            observed = Counter(
                (a.find(f"{SVG}title").text.partition(" — ")[0], a.get(HREF))
                for a in anchors
            )
            self.assertEqual(observed, expected, filename)
            marks = root.findall(f"./{SVG}defs/{SVG}image")
            self.assertTrue(all(m.get(HREF).startswith("data:image/png;base64,") for m in marks))
            references = {"#" + m.get("id") for m in marks}
            self.assertEqual(references, {u.get(HREF) for u in root.findall(f".//{SVG}use")})

    def test_scope_examples(self):
        tracks = {row["name"]: row["track"] for row in self.rows}
        self.assertEqual(tracks["KDA (Kernel Design Agents)"], "Agent4Kernel")
        self.assertEqual(tracks["VibeSys megakernels"], "Model Optimization")
        self.assertEqual(tracks["μSmith"], "End-to-End AI Infra")
        self.assertEqual(tracks["InfraDev"], "End-to-End AI Infra")

    def test_committed_outputs_are_current(self):
        subprocess.run(
            [sys.executable, str(ROOT / "scripts/render_landscape.py"), "--check"],
            check=True, cwd=ROOT, capture_output=True
        )


if __name__ == "__main__":
    unittest.main()
