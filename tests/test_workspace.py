import json
import unittest
from pathlib import Path
from unittest.mock import patch

from streamlit.testing.v1 import AppTest

from formatter import render
from schemas import CONTRACTS
from transformers import transform


class WorkspaceTests(unittest.TestCase):
    def test_notes(self):
        data = transform("Organize notes", "# Café\n- 2 cups\n\nNext:\n1. Buy ‘beans’")
        self.assertEqual(
            data["sections"][1], {"heading": "Next", "points": ["Buy ‘beans’"]}
        )
        self.assertEqual(json.loads(render(data, "JSON")), data)
        self.assertIn("2 cups", render(data, "Bullet points"))

    def test_code_is_only_parsed(self):
        data = transform(
            "Python outline",
            "raise RuntimeError()\nclass A:\n async def go(self):\n  import math",
        )
        self.assertEqual(data["definitions"][1]["name"], "A.go")
        self.assertEqual(data["imports"][0]["line"], 4)
        with self.assertRaisesRegex(ValueError, "line 1"):
            transform("Python outline", "def bad(:")

    def test_format_python(self):
        self.assertEqual(transform("Format Python", "x=[1,2]")["code"], "x = [1, 2]\n")
        with self.assertRaises(ValueError):
            transform("Format Python", "def (:")

    def test_input_limit_and_provider_requirement(self):
        for source in ["   ", "a" * 16001]:
            with self.assertRaises(ValueError):
                transform("Organize notes", source)
        with self.assertRaisesRegex(ValueError, "Groq key"):
            transform("Action plan", "Ship the app")

    def test_ai_modes_validate_output(self):
        with patch("llm_client.groq.Groq") as client:
            complete = (
                client.return_value.__enter__.return_value.chat.completions.create
            )
            for mode in CONTRACTS:
                reply = complete.return_value.choices.__getitem__.return_value
                reply.finish_reason = "stop"
                reply.message.content = '{"wrong":"shape"}'
                with self.assertRaisesRegex(ValueError, "complete structured result"):
                    transform(mode, "source", "mock-key")
                self.assertTrue(
                    complete.call_args.kwargs["response_format"]["json_schema"][
                        "strict"
                    ]
                )
            reply.message.content = '{"task_category":"Release","checklist":[{"item":"Test","status":"Pending"}]}'
            data = transform(
                "Requirements checklist", "Test before release", "mock-key"
            )
            self.assertEqual(data["checklist"][0]["item"], "Test")

    def test_streamlit_reruns_keep_result(self):
        app = AppTest.from_file(
            str(Path(__file__).resolve().parents[1] / "app.py")
        ).run()
        app.button[1].click().run()
        app.button[0].click().run()
        self.assertFalse(app.exception)
        self.assertIn("librarian", app.code[0].value)
        app.segmented_control[0].set_value("JSON").run()
        self.assertIn("sections", json.loads(app.code[0].value))
        app.text_area[0].set_value("new draft").run()
        self.assertIn("previous result", app.info[0].value)
