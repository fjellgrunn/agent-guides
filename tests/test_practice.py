"""Check the practice reader without calling a model, installer or external service."""

import json
import subprocess
import sys
import unittest
from html import unescape

from scripts.practice import CASES, INSTRUCTIONS, LESSONS, LIMIT, compare, exercise
from scripts.render_practice import PAGE, ROOT, render

# The fields come from fresh runs of the three book examples and their extra checks.
EXPECTED = {
    "node": {"rejected": True, "causeCode": "EEXIST", "aCents": 1250, "bCents": 900},
    "python": {
        "memoWrites": 0,
        "otherWrites": 0,
        "zeroWrites": 1,
        "aCents": 0,
        "bCents": 900,
        "boolAllowed": False,
    },
    "rust": {
        "error": "Conflict",
        "stagedCents": 1250,
        "afterCents": None,
        "automaticRollback": False,
    },
}


def encode(data):
    return json.dumps(data, ensure_ascii=False).encode()


def invoke(case, raw=None):
    command = [sys.executable, "-B", "-S", str(ROOT / "guide.py"), "practice", case]
    if raw is not None:
        command.append("--check")
    return subprocess.run(
        command, check=False, input=raw, cwd=LESSONS, capture_output=True, timeout=15
    )


class PracticeTests(unittest.TestCase):
    def test_exercise_is_exactly_one_prompt(self):
        self.assertEqual(tuple(EXPECTED), CASES)
        for name in CASES:
            with self.subTest(name=name):
                res = invoke(name)
                self.assertEqual(res.returncode, 0, res.stderr)
                self.assertEqual(res.stdout, (LESSONS / f"{name}.md").read_bytes())
                self.assertNotIn(b"observations.json", res.stdout)
        with self.assertRaises(ValueError):
            exercise("other")
        self.assertEqual(invoke("other").returncode, 2)

    def test_expected_set_is_complete(self):
        for case, values in EXPECTED.items():
            with self.subTest(case=case):
                res = invoke(case, encode(values))
                self.assertEqual(res.returncode, 0, res.stderr)
                result = json.loads(res.stdout)
                self.assertIs(result["matched"], True)
                self.assertEqual(result["exercise"], case)
                self.assertEqual(len(result["fields"]), len(values))
                self.assertEqual({r["field"] for r in result["fields"]}, set(values))
                for row in result["fields"]:
                    self.assertEqual(row["status"], "matched")
                    self.assertTrue(row["reason"] and row["label"])
                    self.assertEqual(
                        encode(row["expected"]), encode(values[row["field"]])
                    )

    def test_one_mistake_or_uncertainty_at_a_time(self):
        for case, values in EXPECTED.items():
            for name, expected in values.items():
                # 0 == False and 1 == True in Python, but they are different predictions.
                wrong = 0
                if type(expected) is bool:
                    wrong = int(expected)
                elif type(expected) is int:
                    wrong = bool(expected)
                for value, status in [(wrong, "different"), ("unknown", "unresolved")]:
                    with self.subTest(case=case, name=name, status=status):
                        res = compare(case, encode({**values, name: value}))
                        self.assertIs(res["matched"], False)
                        rows = {r["field"]: r["status"] for r in res["fields"]}
                        self.assertEqual(rows.pop(name), status)
                        self.assertEqual(set(rows.values()), {"matched"})

    def test_exit_one_and_no_user_text_echo(self):
        for text in ("unknown", 'FIELD_19 <b>note</b> "é":1e20'):
            data = {**EXPECTED["rust"], "error": text}
            res = invoke("rust", encode(data))
            self.assertEqual(res.returncode, 1)
            self.assertFalse(json.loads(res.stdout)["matched"])
            self.assertNotIn(b"FIELD_19", res.stdout + res.stderr)

    def test_invalid_answers_fail_closed(self):
        valid = EXPECTED["node"]
        raw = encode(valid)
        bad = [
            b"",
            b"[]",
            b"true",
            b"17",
            b"null",
            b"{}",
            b'{"marker":"\xff"}',
            b"[" * 1800 + b"]" * 1800,
            b'{"aCents":1250,' + raw[1:],
            b'{"a\\u0043ents":1250,' + raw[1:],
            raw + raw,
            b"```" + raw + b"```",
            encode({**valid, "marker": None}),
            encode({**valid, "aCents": []}),
            encode({**valid, "aCents": {"count": 1250}}),
            encode({**valid, "aCents": 2**53}),
            encode({**valid, "aCents": -(2**53)}),
            encode({k: v for k, v in valid.items() if k != "aCents"}),
            *(
                raw.replace(b"1250", token)
                for token in (
                    b"1250.0",
                    b"125e1",
                    b"125E1",
                    b"NaN",
                    b"Infinity",
                    b"-Infinity",
                )
            ),
        ]
        for index, body in enumerate(bad):
            with self.subTest(index=index), self.assertRaises(ValueError) as err:
                compare("node", body)
            self.assertEqual(str(err.exception), INSTRUCTIONS)
        res = invoke("node", b'{"marker":"SYNTHETIC_SENTINEL"}')
        self.assertEqual(res.returncode, 2)
        self.assertFalse(res.stdout)
        self.assertNotIn(b"SYNTHETIC_SENTINEL", res.stderr)

    def test_byte_limit_is_inclusive(self):
        raw = encode({**EXPECTED["node"], "causeCode": "é"})
        at_limit = raw.ljust(LIMIT)
        self.assertGreater(len(at_limit), len(at_limit.decode()))
        self.assertEqual(invoke("node", at_limit).returncode, 1)
        self.assertEqual(invoke("node", at_limit + b" ").returncode, 2)

    def test_all_exercises_and_the_footer_link_to_the_same_releases(self):
        page = render().decode()
        reader = json.loads((ROOT / "FJELL_AGENT.json").read_bytes())["distribution"]
        self.assertEqual(page.count("fjellgrunn/books/tree/v0.4.0"), len(CASES) + 1)
        self.assertIn(
            "fjellgrunn/agent-guides/tree/v" + reader["version"] + "/examples/reviews",
            page,
        )

    def test_offline_page_matches_prompts_and_observations(self):
        self.assertEqual(render(), PAGE.read_bytes())
        html = PAGE.read_text(encoding="utf-8")
        self.assertNotIn("<script src=", html)
        self.assertNotIn("{{panels}}", html)
        self.assertIn("default-src 'none'", html)
        self.assertEqual(html.count("data-field="), sum(map(len, EXPECTED.values())))
        for name in CASES:
            self.assertEqual(unescape(html).count(exercise(name)), 1)
            self.assertEqual(html.count(f'<article id="{name}"'), 1)
