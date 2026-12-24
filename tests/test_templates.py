import json
import pathlib
import subprocess
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]
SAMPLE_PATH = REPO_ROOT / "examples" / "live-sample-response.json"
EXPECTED_ENDPOINT = "https://padmapper-rental-scraper.p.rapidapi.com/"
EXPECTED_HOST = "padmapper-rental-scraper.p.rapidapi.com"

N8N_FILES = (
    "workflows/n8n/padmapper-rental-lead-scorer.json",
    "workflows/n8n/padmapper-rent-change-monitor.json",
    "workflows/n8n/padmapper-pet-friendly-comps-digest.json",
)
MAKE_FILES = (
    "workflows/make/padmapper-rental-lead-scorer.blueprint.json",
    "workflows/make/padmapper-rent-change-monitor.blueprint.json",
    "workflows/make/padmapper-pet-friendly-comps-digest.blueprint.json",
)


class TestPadMapperTemplates(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.sample_listings = json.loads(SAMPLE_PATH.read_text(encoding="utf-8"))

    def test_sample_response_is_valid_live_data(self) -> None:
        self.assertEqual(len(self.sample_listings), 5)
        self.assertEqual(self.sample_listings[0]["source"], "padmapper.com")
        self.assertEqual(self.sample_listings[0]["city"], "Austin")
        self.assertEqual(self.sample_listings[2]["lead_score"], 44)

    def test_n8n_workflows_structure_and_code_nodes(self) -> None:
        for rel in N8N_FILES:
            wf = json.loads((REPO_ROOT / rel).read_text(encoding="utf-8"))
            self.assertIn("name", wf)
            self.assertIn("nodes", wf)
            self.assertIn("connections", wf)
            http_nodes = [n for n in wf["nodes"] if n["type"] == "n8n-nodes-base.httpRequest"]
            self.assertEqual(len(http_nodes), 1, rel)
            params = http_nodes[0]["parameters"]
            self.assertEqual(params["url"], EXPECTED_ENDPOINT)
            self.assertEqual(params["method"], "POST")
            headers = {h["name"].lower(): h["value"] for h in params["headerParameters"]["parameters"]}
            self.assertEqual(headers["x-rapidapi-host"], EXPECTED_HOST)
            self.assertIn("RAPIDAPI_KEY", headers["x-rapidapi-key"])

            code_nodes = [n for n in wf["nodes"] if n["type"] == "n8n-nodes-base.code"]
            self.assertEqual(len(code_nodes), 1, rel)
            js_code = code_nodes[0]["parameters"]["jsCode"]
            harness = (
                "const sample = " + json.dumps(self.sample_listings) + ";\n"
                "const $input = { all: () => [{ json: sample }] };\n"
                "const $ = () => ({ first: () => ({ json: { minLeadScore: 35 } }) });\n"
                "const fn = new Function('$input', '$', " + json.dumps(js_code) + ");\n"
                "const out = fn($input, $);\n"
                "console.log(JSON.stringify(out));\n"
            )
            proc = subprocess.run(["node", "-e", harness], text=True, capture_output=True, check=True)
            rows = json.loads(proc.stdout)
            self.assertIsInstance(rows, list, rel)
            self.assertGreater(len(rows), 0, rel)
            self.assertIn("json", rows[0], rel)

    def test_make_blueprints_structure(self) -> None:
        for rel in MAKE_FILES:
            bp = json.loads((REPO_ROOT / rel).read_text(encoding="utf-8"))
            self.assertIn("name", bp)
            self.assertIn("flow", bp)
            self.assertGreaterEqual(len(bp["flow"]), 3)
            http_mod = bp["flow"][0]
            self.assertEqual(http_mod["module"], "http:ActionSendData")
            self.assertEqual(http_mod["mapper"]["url"], EXPECTED_ENDPOINT)
            headers = {h["name"].lower(): h["value"] for h in http_mod["mapper"]["headers"]}
            self.assertEqual(headers["x-rapidapi-host"], EXPECTED_HOST)
            self.assertIn("YOUR_RAPIDAPI_KEY", headers["x-rapidapi-key"])

    def test_schema_jsonld_and_hygiene(self) -> None:
        schema = json.loads((REPO_ROOT / "schema.jsonld").read_text(encoding="utf-8"))
        self.assertEqual(schema["@context"], "https://schema.org")
        self.assertEqual(schema["@graph"][0]["@type"], "SoftwareSourceCode")

        for path in REPO_ROOT.rglob("*"):
            if not path.is_file() or "__pycache__" in path.parts or ".git" in path.parts:
                continue
            rel = path.relative_to(REPO_ROOT).as_posix()
            if rel.startswith(("examples/", "tests/")):
                continue
            text = path.read_text(encoding="utf-8", errors="ignore")
            self.assertNotIn("\u2014", text, f"em dash found in {rel}")
            self.assertNotIn("\u2013", text, f"en dash found in {rel}")


if __name__ == "__main__":
    unittest.main()
